import logging
from datetime import datetime, timezone

from services.weather import fetch_weather
from services.trends import fetch_google_trends
from services.celebrity import fetch_celebrity_trends
from services.news import fetch_news

logger = logging.getLogger(__name__)


NEWS_CATEGORIES_BY_PRODUCT = {
    "food_beverage": "health",
    "fashion_apparel": "entertainment",
    "electronics_accessories": "technology",
}


async def run_pulse_agent(
    latitude: float,
    longitude: float,
    city: str,
    product_category: str | None = None,
) -> dict:
    """
    Pulse Agent — gathers real-world signals from multiple sources in parallel.
    Returns a structured dict of all signals for downstream agents.
    """

    news_category = NEWS_CATEGORIES_BY_PRODUCT.get(product_category)

    # Fetch all signals concurrently
    import asyncio

    results = await asyncio.gather(
        fetch_weather(latitude, longitude, city),
        fetch_news(category=news_category),
        fetch_google_trends(),
        fetch_celebrity_trends(),
        return_exceptions=True,
    )

    signals = {}

    labels = ["weather", "news", "google_trends", "celebrity"]
    for label, result in zip(labels, results):
        if isinstance(result, Exception):
            logger.warning("Pulse source '%s' failed: %s", label, result)
            signals[label] = {
                "type": label,
                "available": False,
                "summary": f"Failed to fetch: {result}",
            }
        else:
            signals[label] = result

    return {
        "agent": "pulse_agent",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "location": {"city": city, "latitude": latitude, "longitude": longitude},
        "product_category": product_category,
        "signals": signals,
    }
