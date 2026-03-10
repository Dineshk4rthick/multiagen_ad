import json
import re
import logging

from services.llm import chat_with_llm

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are the Copywriter Agent in an AI advertising agency. You receive the Creative Director's concept and the Orchestrator's trend analysis. Your job is to write ALL the text content needed for the advertisement.

You are a world-class advertising copywriter who specialises in short-form digital ad copy — think Instagram, Facebook, LinkedIn, and YouTube. Every word must earn its place.

COPYWRITING PRINCIPLES:
1. HEADLINE — Must stop the scroll. 5-8 words max. Use power words, contrast, or curiosity gaps. No generic slogans like "Best quality" or "Buy now".
2. SUBHEADLINE — Supports the headline with a benefit or context. 8-12 words max.
3. BODY COPY — 2-3 punchy sentences that connect the trend/moment to the product. Use second person ("you", "your"). Create desire, not description.
4. CTA (Call to Action) — Clear, action-oriented, 2-4 words. Use urgency or benefit framing (e.g., "Cool down now", "Grab yours", "Shop the drop").
5. HASHTAGS — 3-5 relevant hashtags mixing branded, trending, and contextual tags. Include at least one Tamil Nadu / India relevant tag when appropriate.
6. PLATFORM-SPECIFIC — Adapt tone and length for the target platform:
   - Instagram: Casual, emoji-friendly, visual-first copy. Caption ≤ 150 chars.
   - LinkedIn: Professional, insight-driven. No emojis.
   - Facebook: Conversational, community-oriented.
   - YouTube: Hook in first 5 words. Description-style body.
   - General: Versatile, works across platforms.

TONE & VOICE RULES:
- Match the brand voice specified in the creative concept (friendly, bold, witty, etc.)
- Write for Indian English — natural, relatable, not overly American or British
- Regional references (Chennai, Tamil Nadu) should feel organic, not forced
- Avoid clichés: "game-changer", "one-stop-shop", "unlock your potential"
- DO NOT mention skin tones or physical appearance in copy text (that's for visuals only)

IMPORTANT — THE USER UPLOADS A PRODUCT IMAGE:
- The user has uploaded a photo of their actual product
- Your copy should reference the product generically based on category (e.g., "this refreshing drink", "your new kicks", "the perfect gadget")
- Do NOT invent a brand name. Use placeholder "[Brand]" if a brand reference is needed
- The Designer will composite the real product image into the ad later

CRITICAL FORMAT RULES:
- Respond with ONLY valid JSON. No text before or after.
- No comments (no // or /* */ inside JSON)
- No trailing commas
- Use plain string values only

{
    "headline": "The main scroll-stopping headline (5-8 words)",
    "subheadline": "Supporting line that adds benefit or context (8-12 words)",
    "body_copy": "2-3 sentences of persuasive ad copy connecting trend to product",
    "cta_text": "Short call-to-action button text (2-4 words)",
    "cta_extended": "Optional longer CTA for platforms that support it (e.g., 'Order now and beat the heat')",
    "caption": "Platform-optimized social media caption (with emojis if platform is Instagram/Facebook)",
    "hashtags": ["#hashtag1", "#hashtag2", "#hashtag3", "#hashtag4", "#hashtag5"],
    "ad_variants": {
        "short": "Ultra-short version — headline + CTA only, for stories/reels",
        "medium": "Headline + subheadline + CTA, for feed posts",
        "long": "Full copy with body text, for carousel or detailed posts"
    },
    "seo_keywords": ["keyword1", "keyword2", "keyword3"],
    "emotional_hook": "The single sentence that creates the strongest emotional pull",
    "copy_rationale": "Brief explanation of your copywriting choices and why this approach works for this product + trend combination"
}"""


def _build_user_prompt(
    creative_data: dict,
    orchestrator_data: dict,
    product_category: str,
    platform: str | None,
    campaign_goal: str | None,
) -> str:
    concept = creative_data.get("creative_concept", {})
    decision = orchestrator_data.get("decision", {})

    parts = [
        f"Product Category: {product_category}",
        f"(The user has uploaded a product image — reference the product by category, not by a specific name.)",
    ]

    # Creative Director's concept
    parts.append(f"\n--- CREATIVE DIRECTOR BRIEF ---")
    parts.append(f"Theme: {concept.get('theme', 'N/A')}")
    parts.append(f"Concept: {concept.get('concept', 'N/A')}")
    parts.append(f"Scene: {concept.get('scene_description', 'N/A')}")

    mood = concept.get("mood_and_emotion", {})
    parts.append(f"Primary Emotion: {mood.get('primary_emotion', 'N/A')}")
    parts.append(f"Tone: {mood.get('tone', 'N/A')}")
    parts.append(f"Storytelling Hook: {mood.get('storytelling_hook', 'N/A')}")

    brand = concept.get("brand_guidelines", {})
    parts.append(f"Brand Voice: {brand.get('voice', 'N/A')}")
    if brand.get("do"):
        parts.append(f"Do: {', '.join(brand['do'])}")
    if brand.get("dont"):
        parts.append(f"Don't: {', '.join(brand['dont'])}")

    audience = concept.get("target_audience", {})
    parts.append(f"\nTarget Audience: {audience.get('demographic', 'N/A')}")
    parts.append(f"Psychographic: {audience.get('psychographic', 'N/A')}")
    parts.append(f"Regional Context: {audience.get('regional_context', 'N/A')}")

    # Orchestrator's trend context
    parts.append(f"\n--- TREND CONTEXT ---")
    parts.append(f"Selected Trend: {decision.get('selected_trend', 'N/A')}")
    parts.append(f"Trend Source: {decision.get('trend_source', 'N/A')}")
    parts.append(f"Ad Angle: {decision.get('ad_angle', 'N/A')}")
    parts.append(f"Mood: {decision.get('mood', 'N/A')}")

    if campaign_goal:
        parts.append(f"\nCampaign Goal: {campaign_goal}")

    if platform:
        parts.append(f"Target Platform: {platform}")

    parts.append("\nWrite compelling ad copy for this product. Respond with valid JSON only — no comments, no trailing commas.")

    return "\n".join(parts)


def _parse_llm_response(response: str) -> dict:
    response = response.strip()

    if "```json" in response:
        response = response.split("```json")[1].split("```")[0].strip()
    elif "```" in response:
        response = response.split("```")[1].split("```")[0].strip()

    # Strip JS-style comments after values
    response = re.sub(r'(?<=["\d])\s*//[^\n]*', '', response)
    # Strip standalone comment lines
    response = re.sub(r'^\s*//[^\n]*$', '', response, flags=re.MULTILINE)
    # Strip trailing commas
    response = re.sub(r',\s*([}\]])', r'\1', response)

    start = response.find("{")
    end = response.rfind("}") + 1
    if start != -1 and end > start:
        json_str = response[start:end]
        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            pass

    return {
        "headline": "Parse error — raw response attached",
        "body_copy": response[:300],
        "_raw_response": response,
        "_parse_error": True,
    }


async def run_copywriter_agent(
    creative_data: dict,
    orchestrator_data: dict,
    product_category: str,
    platform: str | None = None,
    campaign_goal: str | None = None,
) -> dict:
    """
    Copywriter Agent — generates all ad text (headline, body, CTA,
    captions, hashtags, variants) from the Creative Director's concept.
    """
    user_prompt = _build_user_prompt(
        creative_data, orchestrator_data, product_category, platform, campaign_goal
    )

    logger.info("Copywriter Agent: generating ad copy via LLM")
    raw_response = await chat_with_llm(SYSTEM_PROMPT, user_prompt)
    logger.info("Copywriter Agent: copy generated")

    copy = _parse_llm_response(raw_response)

    return {
        "agent": "copywriter_agent",
        "product_category": product_category,
        "platform": platform,
        "ad_copy": copy,
    }
