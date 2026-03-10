import io
import os
import json
import uuid
import base64
import logging
from urllib.parse import urljoin

import httpx

logger = logging.getLogger(__name__)

COMFYUI_URL = os.getenv("COMFYUI_URL", "http://127.0.0.1:8188")

# Flux Schnell workflow template for ComfyUI
# This is a minimal txt2img workflow using Flux Schnell fp16
FLUX_SCHNELL_WORKFLOW = {
    "3": {
        "class_type": "KSampler",
        "inputs": {
            "seed": 0,
            "steps": 4,
            "cfg": 1.0,
            "sampler_name": "euler",
            "scheduler": "simple",
            "denoise": 1.0,
            "model": ["4", 0],
            "positive": ["6", 0],
            "negative": ["7", 0],
            "latent_image": ["5", 0],
        },
    },
    "4": {
        "class_type": "CheckpointLoaderSimple",
        "inputs": {
            "ckpt_name": "flux1-schnell-fp16.safetensors",
        },
    },
    "5": {
        "class_type": "EmptyLatentImage",
        "inputs": {
            "width": 1024,
            "height": 1024,
            "batch_size": 1,
        },
    },
    "6": {
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "",
            "clip": ["4", 1],
        },
    },
    "7": {
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "",
            "clip": ["4", 1],
        },
    },
    "8": {
        "class_type": "VAEDecode",
        "inputs": {
            "samples": ["3", 0],
            "vae": ["4", 2],
        },
    },
    "9": {
        "class_type": "SaveImage",
        "inputs": {
            "filename_prefix": "pulse_ad",
            "images": ["8", 0],
        },
    },
}

# Aspect ratio → pixel dimensions
ASPECT_DIMENSIONS = {
    "1:1": (1024, 1024),
    "4:5": (896, 1120),
    "16:9": (1344, 768),
    "9:16": (768, 1344),
}


def _build_workflow(prompt: str, width: int, height: int, seed: int | None = None) -> dict:
    """Build a Flux Schnell ComfyUI workflow with the given prompt and dimensions."""
    import copy

    workflow = copy.deepcopy(FLUX_SCHNELL_WORKFLOW)

    # Set prompt
    workflow["6"]["inputs"]["text"] = prompt
    # Negative prompt (minimal for Flux)
    workflow["7"]["inputs"]["text"] = "blurry, low quality, distorted, watermark, text, logo"
    # Set dimensions
    workflow["5"]["inputs"]["width"] = width
    workflow["5"]["inputs"]["height"] = height
    # Set seed
    if seed is None:
        import random
        seed = random.randint(0, 2**32 - 1)
    workflow["3"]["inputs"]["seed"] = seed

    return workflow


async def check_comfyui_available() -> bool:
    """Check if ComfyUI server is reachable."""
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(f"{COMFYUI_URL}/system_stats")
            return resp.status_code == 200
    except (httpx.ConnectError, httpx.TimeoutException):
        return False


async def generate_image(
    prompt: str,
    aspect_ratio: str = "1:1",
    seed: int | None = None,
) -> dict:
    """
    Send a Flux Schnell generation request to ComfyUI.

    Returns:
        dict with 'success', 'image_data' (base64), 'filename', or 'error'.
    """
    width, height = ASPECT_DIMENSIONS.get(aspect_ratio, (1024, 1024))
    workflow = _build_workflow(prompt, width, height, seed)

    client_id = str(uuid.uuid4())
    payload = {"prompt": workflow, "client_id": client_id}

    try:
        async with httpx.AsyncClient(timeout=300) as client:
            # Queue the prompt
            resp = await client.post(f"{COMFYUI_URL}/prompt", json=payload)
            resp.raise_for_status()
            result = resp.json()
            prompt_id = result["prompt_id"]

            logger.info(f"ComfyUI: queued prompt {prompt_id}, waiting for completion...")

            # Poll for completion
            import asyncio
            for _ in range(120):  # 120 * 2.5s = 5 min max
                await asyncio.sleep(2.5)
                history_resp = await client.get(f"{COMFYUI_URL}/history/{prompt_id}")
                if history_resp.status_code != 200:
                    continue
                history = history_resp.json()
                if prompt_id in history:
                    outputs = history[prompt_id].get("outputs", {})
                    # Find the SaveImage node output
                    for node_id, node_output in outputs.items():
                        if "images" in node_output:
                            img_info = node_output["images"][0]
                            filename = img_info["filename"]
                            subfolder = img_info.get("subfolder", "")
                            img_type = img_info.get("type", "output")

                            # Download the image
                            params = {
                                "filename": filename,
                                "subfolder": subfolder,
                                "type": img_type,
                            }
                            img_resp = await client.get(
                                f"{COMFYUI_URL}/view", params=params
                            )
                            img_resp.raise_for_status()

                            image_b64 = base64.b64encode(img_resp.content).decode()
                            logger.info(f"ComfyUI: image generated — {filename}")

                            return {
                                "success": True,
                                "image_data": image_b64,
                                "filename": filename,
                                "width": width,
                                "height": height,
                            }

            return {"success": False, "error": "ComfyUI: generation timed out after 5 minutes"}

    except httpx.ConnectError:
        return {"success": False, "error": f"ComfyUI not reachable at {COMFYUI_URL}"}
    except Exception as e:
        return {"success": False, "error": f"ComfyUI error: {str(e)}"}


async def remove_background_birefnet(image_bytes: bytes) -> dict:
    """
    Send a product image to BiRefNet (running on ComfyUI or standalone)
    for background removal / product cutout.

    Falls back to returning the original image if BiRefNet is not available.
    """
    try:
        # BiRefNet via ComfyUI custom node workflow
        # Upload image first
        async with httpx.AsyncClient(timeout=60) as client:
            files = {"image": ("product.png", image_bytes, "image/png")}
            upload_resp = await client.post(
                f"{COMFYUI_URL}/upload/image", files=files
            )
            upload_resp.raise_for_status()
            upload_result = upload_resp.json()
            image_name = upload_result.get("name", "product.png")

            # BiRefNet workflow for background removal
            birefnet_workflow = {
                "1": {
                    "class_type": "LoadImage",
                    "inputs": {"image": image_name},
                },
                "2": {
                    "class_type": "BiRefNet",
                    "inputs": {"image": ["1", 0]},
                },
                "3": {
                    "class_type": "SaveImage",
                    "inputs": {
                        "filename_prefix": "cutout",
                        "images": ["2", 0],
                    },
                },
            }

            client_id = str(uuid.uuid4())
            payload = {"prompt": birefnet_workflow, "client_id": client_id}
            resp = await client.post(f"{COMFYUI_URL}/prompt", json=payload)
            resp.raise_for_status()
            prompt_id = resp.json()["prompt_id"]

            import asyncio
            for _ in range(60):
                await asyncio.sleep(2)
                history_resp = await client.get(f"{COMFYUI_URL}/history/{prompt_id}")
                if history_resp.status_code != 200:
                    continue
                history = history_resp.json()
                if prompt_id in history:
                    outputs = history[prompt_id].get("outputs", {})
                    for node_id, node_output in outputs.items():
                        if "images" in node_output:
                            img_info = node_output["images"][0]
                            params = {
                                "filename": img_info["filename"],
                                "subfolder": img_info.get("subfolder", ""),
                                "type": img_info.get("type", "output"),
                            }
                            img_resp = await client.get(
                                f"{COMFYUI_URL}/view", params=params
                            )
                            img_resp.raise_for_status()

                            cutout_b64 = base64.b64encode(img_resp.content).decode()
                            logger.info("BiRefNet: product cutout complete")
                            return {
                                "success": True,
                                "image_data": cutout_b64,
                            }

            return {"success": False, "error": "BiRefNet: timed out"}

    except httpx.ConnectError:
        logger.warning("BiRefNet/ComfyUI not available — returning original image")
        return {
            "success": False,
            "error": "BiRefNet not available — product will be used as-is",
            "fallback_image": base64.b64encode(image_bytes).decode(),
        }
    except Exception as e:
        logger.warning(f"BiRefNet error: {e}")
        return {
            "success": False,
            "error": str(e),
            "fallback_image": base64.b64encode(image_bytes).decode(),
        }
