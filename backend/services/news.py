import os

import httpx


CATEGORY_QUERY_MAP = {
    "health": "health OR food OR wellness",
    "entertainment": "entertainment OR celebrity OR fashion",
    "technology": "technology OR gadgets OR electronics",
}


async def fetch_news(category: str | None = None) -> dict:
    api_key = os.getenv("NEWSDATA_API_KEY")
    if not api_key:
        return {
            "type": "news",
            "available": False,
            "articles": [],
            "summary": "NewsData.io API not configured",
        }

    url = "https://newsdata.io/api/1/latest"
    params = {
        "apikey": api_key,
        "country": "in",
        "language": "en",
        "q": "Tamil Nadu",
        "size": 10,
    }
    if category and category in CATEGORY_QUERY_MAP:
        params["q"] = f"Tamil Nadu AND ({CATEGORY_QUERY_MAP[category]})"

    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(url, params=params)

        if resp.status_code != 200:
            return {
                "type": "news",
                "available": False,
                "articles": [],
                "summary": f"NewsData.io returned status {resp.status_code}",
            }

        data = resp.json()

        if data.get("status") != "success":
            return {
                "type": "news",
                "available": False,
                "articles": [],
                "summary": f"NewsData.io error: {data.get('results', {}).get('message', 'Unknown')}",
            }

        articles = [
            {
                "title": a.get("title", ""),
                "source": a.get("source_name", "Unknown"),
                "description": a.get("description", ""),
            }
            for a in data.get("results", [])
            if a.get("title")
        ]

        # Fallback to general Tamil Nadu news if category query returned nothing
        if not articles and category:
            params["q"] = "Tamil Nadu"
            resp = await client.get(url, params=params)
            if resp.status_code == 200:
                fallback_data = resp.json()
                if fallback_data.get("status") == "success":
                    articles = [
                        {
                            "title": a.get("title", ""),
                            "source": a.get("source_name", "Unknown"),
                            "description": a.get("description", ""),
                        }
                        for a in fallback_data.get("results", [])
                        if a.get("title")
                    ]
                    category = "general (fallback)"

    headlines = [a["title"] for a in articles[:5]]

    return {
        "type": "news",
        "region": "Tamil Nadu",
        "available": bool(articles),
        "category": category or "general",
        "articles": articles,
        "top_headline": headlines[0] if headlines else None,
        "summary": f"Top news (Tamil Nadu): {'; '.join(headlines[:3])}" if headlines else "No news found",
    }
