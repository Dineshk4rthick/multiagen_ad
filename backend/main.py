import os
import logging
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Query, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from agents.pulse_agent import run_pulse_agent
from agents.orchestrator_agent import run_orchestrator_agent
from agents.creative_director_agent import run_creative_director_agent
from agents.copywriter_agent import run_copywriter_agent
from agents.designer_agent import run_designer_agent

load_dotenv()

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Pulse Ads Backend", version="0.1.0")

# Ensure outputs directory exists for generated images
OUTPUTS_DIR = Path(__file__).parent / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)
app.mount("/outputs", StaticFiles(directory=str(OUTPUTS_DIR)), name="outputs")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DEFAULT_LAT = float(os.getenv("DEFAULT_LATITUDE", "13.0827"))
DEFAULT_LON = float(os.getenv("DEFAULT_LONGITUDE", "80.2707"))
DEFAULT_CITY = os.getenv("DEFAULT_CITY", "Chennai")


@app.get("/")
def health():
    return {"status": "ok", "service": "pulse-ads-backend"}


@app.get("/api/pulse")
async def get_pulse_signals(
    latitude: float = Query(DEFAULT_LAT, description="Location latitude"),
    longitude: float = Query(DEFAULT_LON, description="Location longitude"),
    city: str = Query(DEFAULT_CITY, description="City name"),
    category: str | None = Query(None, description="Product category"),
):
    result = await run_pulse_agent(latitude, longitude, city, category)
    return result


@app.get("/api/orchestrate")
async def orchestrate(
    latitude: float = Query(DEFAULT_LAT),
    longitude: float = Query(DEFAULT_LON),
    city: str = Query(DEFAULT_CITY),
    category: str = Query(..., description="Product category: food_beverage, fashion_apparel, electronics_accessories"),
    campaign_goal: str | None = Query(None, description="Optional campaign goal"),
):
    # Step 1: Run Pulse Agent to gather signals
    pulse_data = await run_pulse_agent(latitude, longitude, city, category)

    # Step 2: Run Orchestrator Agent to analyze signals and pick a trend
    orchestrator_result = await run_orchestrator_agent(pulse_data, category, campaign_goal)

    return {
        "pulse": pulse_data,
        "orchestrator": orchestrator_result,
    }


@app.get("/api/creative")
async def creative_pipeline(
    latitude: float = Query(DEFAULT_LAT),
    longitude: float = Query(DEFAULT_LON),
    city: str = Query(DEFAULT_CITY),
    category: str = Query(..., description="Product category: food_beverage, fashion_apparel, electronics_accessories"),
    campaign_goal: str | None = Query(None, description="Optional campaign goal"),
    platform: str | None = Query(None, description="Target platform: instagram, linkedin, facebook, youtube"),
):
    # Step 1: Pulse Agent — gather real-world signals
    pulse_data = await run_pulse_agent(latitude, longitude, city, category)

    # Step 2: Orchestrator Agent — select the best trend
    orchestrator_result = await run_orchestrator_agent(pulse_data, category, campaign_goal)

    # Step 3: Creative Director — build full creative concept
    creative_result = await run_creative_director_agent(
        orchestrator_result, pulse_data, category, platform, campaign_goal
    )

    return {
        "pulse": pulse_data,
        "orchestrator": orchestrator_result,
        "creative_director": creative_result,
    }


@app.get("/api/copy")
async def copy_pipeline(
    latitude: float = Query(DEFAULT_LAT),
    longitude: float = Query(DEFAULT_LON),
    city: str = Query(DEFAULT_CITY),
    category: str = Query(..., description="Product category: food_beverage, fashion_apparel, electronics_accessories"),
    campaign_goal: str | None = Query(None, description="Optional campaign goal"),
    platform: str | None = Query(None, description="Target platform: instagram, linkedin, facebook, youtube"),
):
    # Step 1: Pulse Agent — gather real-world signals
    pulse_data = await run_pulse_agent(latitude, longitude, city, category)

    # Step 2: Orchestrator Agent — select the best trend
    orchestrator_result = await run_orchestrator_agent(pulse_data, category, campaign_goal)

    # Step 3: Creative Director — build full creative concept
    creative_result = await run_creative_director_agent(
        orchestrator_result, pulse_data, category, platform, campaign_goal
    )

    # Step 4: Copywriter — generate all ad text
    copy_result = await run_copywriter_agent(
        creative_result, orchestrator_result, category, platform, campaign_goal
    )

    return {
        "pulse": pulse_data,
        "orchestrator": orchestrator_result,
        "creative_director": creative_result,
        "copywriter": copy_result,
    }


@app.post("/api/generate")
async def generate_ad(
    product_image: UploadFile = File(..., description="Product image uploaded by the user"),
    category: str = Form(..., description="Product category selected by the user"),
    city: str = Form(DEFAULT_CITY),
    latitude: float = Form(DEFAULT_LAT),
    longitude: float = Form(DEFAULT_LON),
    campaign_goal: str | None = Form(None),
    platform: str | None = Form(None),
):
    """
    Full pipeline: Pulse → Orchestrator → Creative Director → Copywriter → Designer.
    Accepts a product image upload and category selection from the user.
    Returns the final composite ad image + all intermediate agent outputs.
    """
    import base64

    # Read the uploaded product image
    product_bytes = await product_image.read()

    # Step 1: Pulse Agent
    pulse_data = await run_pulse_agent(latitude, longitude, city, category)

    # Step 2: Orchestrator Agent
    orchestrator_result = await run_orchestrator_agent(pulse_data, category, campaign_goal)

    # Step 3: Creative Director
    creative_result = await run_creative_director_agent(
        orchestrator_result, pulse_data, category, platform, campaign_goal
    )

    # Step 4: Copywriter
    copy_result = await run_copywriter_agent(
        creative_result, orchestrator_result, category, platform, campaign_goal
    )

    # Step 5: Designer — generates the final ad image
    aspect_ratio = creative_result.get("creative_concept", {}).get(
        "platform_optimization", {}
    ).get("aspect_ratio", "1:1")

    designer_result = await run_designer_agent(
        creative_result, copy_result, product_bytes, aspect_ratio
    )

    # Save generated image to outputs/
    final_image_data = designer_result.get("final_image", {}).get("image_data")
    saved_filename = None
    if final_image_data:
        import uuid
        saved_filename = f"ad_{uuid.uuid4().hex[:8]}.png"
        output_path = OUTPUTS_DIR / saved_filename
        output_path.write_bytes(base64.b64decode(final_image_data))

    return {
        "pulse": pulse_data,
        "orchestrator": orchestrator_result,
        "creative_director": creative_result,
        "copywriter": copy_result,
        "designer": designer_result,
        "output_image_url": f"/outputs/{saved_filename}" if saved_filename else None,
    }
