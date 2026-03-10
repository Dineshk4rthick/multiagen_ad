import re
import logging

import httpx

logger = logging.getLogger(__name__)


async def fetch_google_trends() -> dict:
    """
    Fetch Google Trends daily trending searches via their public RSS feed.
    No API key needed — works reliably unlike the unofficial pytrends library.
    """
    url = "https://trends.google.com/trending/rss?geo=IN-TN"

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(url)

            if resp.status_code != 200:
                return {
                    "type": "google_trends",
                    "available": False,
                    "trending_topics": [],
                    "summary": f"Google Trends RSS returned status {resp.status_code}",
                }

            text = resp.text

        topics: list[str] = []
        items = re.findall(r"<item>.*?</item>", text, re.DOTALL)
        for item in items[:10]:
            title_match = re.search(r"<title>(.*?)</title>", item)
            if title_match:
                topics.append(title_match.group(1))

        return {
            "type": "google_trends",
            "available": bool(topics),
            "region": "Tamil Nadu, India",
            "trending_topics": topics,
            "top_topic": topics[0] if topics else None,
            "summary": f"Trending in Tamil Nadu: {', '.join(topics[:5])}" if topics else "No trends found",
        }
    except Exception as e:
        logger.warning("Google Trends fetch failed: %s", e)
        return {
            "type": "google_trends",
            "available": False,
            "trending_topics": [],
            "summary": f"Google Trends unavailable: {e}",
        }
