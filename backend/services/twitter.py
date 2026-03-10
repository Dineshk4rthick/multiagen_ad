import os

import httpx


async def fetch_twitter_trends() -> dict:
    bearer = os.getenv("TWITTER_BEARER_TOKEN")
    if not bearer or bearer.startswith("your_"):
        return {
            "type": "twitter_trends",
            "available": False,
            "trending_topics": [],
            "summary": "Twitter/X Trends requires Pro API plan ($5000/mo) — skipped. Using Google Trends instead.",
        }

    # WOEID 2295424 = Chennai, 23424848 = India
    url = "https://api.x.com/2/trends/by/woeid/23424848"
    headers = {"Authorization": f"Bearer {bearer}"}

    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url, headers=headers)

        if resp.status_code != 200:
            return {
                "type": "twitter_trends",
                "available": False,
                "trending_topics": [],
                "summary": f"Twitter API returned status {resp.status_code}",
            }

        data = resp.json()

    trends = data.get("data", [])
    topics = [
        {
            "name": t.get("trend_name", t.get("name", "")),
            "tweet_count": t.get("tweet_count"),
        }
        for t in trends[:10]
    ]

    names = [t["name"] for t in topics]

    return {
        "type": "twitter_trends",
        "available": True,
        "trending_topics": topics,
        "top_topic": names[0] if names else None,
        "summary": f"Trending on X (India): {', '.join(names[:5])}",
    }
