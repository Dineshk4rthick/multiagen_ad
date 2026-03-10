import json
import re
import base64
import logging

from services.llm import chat_with_llm
from services.comfyui import check_comfyui_available, generate_image, remove_background_birefnet
from services.image_compositor import composite_ad

logger = logging.getLogger(__name__)

PROMPT_ENGINEER_SYSTEM = """You are a Flux Schnell prompt engineer. You take a creative scene description from an ad agency's Creative Director and convert it into an optimized image generation prompt.

RULES FOR FLUX SCHNELL PROMPTS:
1. Be descriptive but concise — Flux Schnell works best with 50-100 word prompts
2. Front-load the most important visual elements
3. Include: subject, setting, lighting, mood, style, camera angle
4. Use photography-style keywords: "product photography", "editorial", "lifestyle shot", "cinematic lighting"
5. Add quality boosters: "high quality", "professional", "8k", "detailed"
6. Specify the art/photo style clearly
7. Do NOT include text or words that should appear in the image (text is composited later)
8. REMOVE any product from the scene — we composite the real product image on top later
9. Instead of showing the product, leave NEGATIVE SPACE or an EMPTY SURFACE where the product will be placed
10. If the scene has someone holding/using a product, describe them with empty hands or a generic gesture — the product gets composited in later

CRITICAL: The output is just the background/scene — the actual product photo gets layered on top.

Respond with ONLY valid JSON:
{
    "flux_prompt": "the optimized prompt for Flux Schnell",
    "negative_prompt": "what to avoid in the generation",
    "style_tags": "comma-separated style modifiers"
}"""


def _build_prompt_engineer_input(creative_concept: dict) -> str:
    """Build a prompt for the LLM to optimize the scene into a Flux prompt."""
    parts = [
        f"Scene Description: {creative_concept.get('scene_description', '')}",
    ]

    style = creative_concept.get("visual_style", {})
    parts.append(f"Photography Style: {style.get('photography_style', 'lifestyle photography')}")
    parts.append(f"Lighting: {style.get('lighting', 'natural daylight')}")
    parts.append(f"Texture/Feel: {style.get('texture_feel', 'clean and polished')}")

    colors = style.get("color_palette", {})
    parts.append(f"Color Mood: {colors.get('mood_colors', 'warm tones')}")

    mood = creative_concept.get("mood_and_emotion", {})
    parts.append(f"Emotion: {mood.get('primary_emotion', '')}")
    parts.append(f"Tone: {mood.get('tone', '')}")

    placement = creative_concept.get("product_placement", {})
    parts.append(f"Product Placement: {placement.get('position', 'foreground-center')} — leave empty space here for the product composite")

    parts.append("\nConvert this into an optimized Flux Schnell prompt. Remember: NO product in the scene — just the background/setting with space for the product to be composited in. Respond with JSON only.")

    return "\n".join(parts)


def _parse_prompt_response(response: str) -> dict:
    response = response.strip()

    if "```json" in response:
        response = response.split("```json")[1].split("```")[0].strip()
    elif "```" in response:
        response = response.split("```")[1].split("```")[0].strip()

    response = re.sub(r'(?<=["\d])\s*//[^\n]*', '', response)
    response = re.sub(r'^\s*//[^\n]*$', '', response, flags=re.MULTILINE)
    response = re.sub(r',\s*([}\]])', r'\1', response)

    start = response.find("{")
    end = response.rfind("}") + 1
    if start != -1 and end > start:
        try:
            return json.loads(response[start:end])
        except json.JSONDecodeError:
            pass

    # Fallback — use the raw text as the prompt
    return {
        "flux_prompt": response[:500],
        "negative_prompt": "blurry, low quality, distorted",
        "style_tags": "professional photography",
    }


async def run_designer_agent(
    creative_data: dict,
    copy_data: dict,
    product_image_bytes: bytes | None = None,
    aspect_ratio: str = "1:1",
) -> dict:
    """
    Designer Agent — the full image generation pipeline:
    1. Prompt engineering (LLM optimizes scene → Flux prompt)
    2. Background generation (ComfyUI / Flux Schnell)
    3. Product cutout (BiRefNet)
    4. Compositing (PIL: background + product + text)
    """
    creative_concept = creative_data.get("creative_concept", {})
    ad_copy = copy_data.get("ad_copy", {})

    # Determine aspect ratio from creative concept if not provided
    layout = creative_concept.get("layout", {})
    concept_format = layout.get("format", "")
    if concept_format in ("square_1x1", "portrait_4x5", "landscape_16x9", "story_9x16"):
        aspect_ratio = concept_format
    platform_ar = creative_concept.get("platform_optimization", {}).get("aspect_ratio", "")
    if platform_ar in ("1:1", "4:5", "16:9", "9:16"):
        aspect_ratio = platform_ar

    # === STEP 1: Prompt Engineering ===
    logger.info("Designer Agent: Step 1 — engineering Flux Schnell prompt")
    prompt_input = _build_prompt_engineer_input(creative_concept)
    raw_prompt_response = await chat_with_llm(PROMPT_ENGINEER_SYSTEM, prompt_input)
    prompt_data = _parse_prompt_response(raw_prompt_response)

    flux_prompt = prompt_data.get("flux_prompt", "")
    negative_prompt = prompt_data.get("negative_prompt", "")
    style_tags = prompt_data.get("style_tags", "")

    # Append style tags to the prompt
    if style_tags:
        flux_prompt = f"{flux_prompt}, {style_tags}"

    logger.info(f"Designer Agent: Flux prompt ready ({len(flux_prompt)} chars)")

    # === STEP 2: Background Generation via ComfyUI ===
    background_b64 = None
    comfyui_status = "not_attempted"

    comfyui_available = await check_comfyui_available()
    if comfyui_available:
        logger.info("Designer Agent: Step 2 — generating background via ComfyUI")
        bg_result = await generate_image(flux_prompt, aspect_ratio)
        if bg_result["success"]:
            background_b64 = bg_result["image_data"]
            comfyui_status = "success"
            logger.info("Designer Agent: background generated successfully")
        else:
            comfyui_status = f"failed: {bg_result.get('error', 'unknown')}"
            logger.warning(f"Designer Agent: ComfyUI generation failed — {bg_result.get('error')}")
    else:
        comfyui_status = "unavailable"
        logger.info("Designer Agent: ComfyUI not available — using gradient placeholder")

    # === STEP 3: Product Cutout via BiRefNet ===
    product_b64 = None
    cutout_status = "no_product_image"

    if product_image_bytes:
        if comfyui_available:
            logger.info("Designer Agent: Step 3 — removing product background via BiRefNet")
            cutout_result = await remove_background_birefnet(product_image_bytes)
            if cutout_result["success"]:
                product_b64 = cutout_result["image_data"]
                cutout_status = "success"
            else:
                cutout_status = f"fallback: {cutout_result.get('error', '')}"
                product_b64 = cutout_result.get("fallback_image")
        else:
            # No BiRefNet available — use product image as-is
            product_b64 = base64.b64encode(product_image_bytes).decode()
            cutout_status = "used_original (BiRefNet unavailable)"

    # === STEP 4: Compositing ===
    logger.info("Designer Agent: Step 4 — compositing final ad image")
    composite_result = composite_ad(
        background_b64=background_b64,
        product_b64=product_b64,
        creative_concept=creative_concept,
        ad_copy=ad_copy,
        aspect_ratio=aspect_ratio,
    )

    return {
        "agent": "designer_agent",
        "flux_prompt": flux_prompt,
        "negative_prompt": negative_prompt,
        "aspect_ratio": aspect_ratio,
        "pipeline_status": {
            "prompt_engineering": "success",
            "background_generation": comfyui_status,
            "product_cutout": cutout_status,
            "compositing": "success" if composite_result.get("image_data") else "failed",
        },
        "final_image": {
            "image_data": composite_result.get("image_data"),
            "width": composite_result.get("width"),
            "height": composite_result.get("height"),
            "format": composite_result.get("format", "png"),
        },
    }
