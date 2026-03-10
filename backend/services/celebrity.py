import os

import httpx


# Top Tamil/Indian actors & directors to track for trending titles
TRACKED_CELEBRITIES = [
    {"id": "nm0474774", "name": "Shah Rukh Khan"},
    {"id": "nm1154908", "name": "Vijay Thalapathy"},
    {"id": "nm0004772", "name": "Rajinikanth"},
    {"id": "nm3718007", "name": "Dhanush"},
    {"id": "nm1667246", "name": "Suriya"},
    {"id": "nm0006398", "name": "Kamal Haasan"},
]


async def fetch_celebrity_trends() -> dict:
    rapidapi_key = os.getenv("RAPIDAPI_KEY")
    if not rapidapi_key:
        return {
            "type": "celebrity",
            "available": False,
            "celebrities": [],
            "summary": "IMDB RapidAPI key not configured",
        }

    headers = {
        "x-rapidapi-host": "imdb236.p.rapidapi.com",
        "x-rapidapi-key": rapidapi_key,
    }

    celebrities = []

    async with httpx.AsyncClient(timeout=15) as client:
        for celeb in TRACKED_CELEBRITIES:
            try:
                url = f"https://imdb236.p.rapidapi.com/api/imdb/cast/{celeb['id']}/titles"
                resp = await client.get(url, headers=headers)

                if resp.status_code != 200:
                    continue

                data = resp.json()
                titles = data if isinstance(data, list) else data.get("titles", data.get("results", []))

                recent_titles = []
                if isinstance(titles, list):
                    for t in titles[:3]:
                        title_info = {
                            "name": t.get("primaryTitle", t.get("title", "")),
                            "year": t.get("startYear", t.get("year", "")),
                            "type": t.get("type", t.get("titleType", "")),
                        }
                        if title_info["name"]:
                            recent_titles.append(title_info)

                if recent_titles:
                    celebrities.append({
                        "name": celeb["name"],
                        "imdb_id": celeb["id"],
                        "recent_titles": recent_titles,
                    })
            except Exception:
                continue

    if not celebrities:
        return {
            "type": "celebrity",
            "available": False,
            "celebrities": [],
            "summary": "No celebrity data retrieved from IMDB",
        }

    # Build summary from the first few celebrities with titles
    summary_parts = []
    for c in celebrities[:3]:
        latest = c["recent_titles"][0]["name"] if c["recent_titles"] else "N/A"
        summary_parts.append(f"{c['name']} → {latest}")

    return {
        "type": "celebrity",
        "available": True,
        "celebrities": celebrities,
        "top_celebrity": celebrities[0]["name"] if celebrities else None,
        "summary": f"Celebrity trends: {'; '.join(summary_parts)}",
    }
