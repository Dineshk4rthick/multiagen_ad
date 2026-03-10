import httpx


WEATHER_DESCRIPTIONS = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}

MOOD_MAP = {
    "Clear sky": "bright and energetic",
    "Mainly clear": "bright and energetic",
    "Partly cloudy": "pleasant and mild",
    "Overcast": "cozy and muted",
    "Foggy": "mysterious and calm",
    "Depositing rime fog": "mysterious and calm",
    "Light drizzle": "cozy and reflective",
    "Moderate drizzle": "cozy and reflective",
    "Dense drizzle": "cozy and indoor",
    "Slight rain": "rainy and cozy",
    "Moderate rain": "rainy and cozy",
    "Heavy rain": "dramatic and indoor",
    "Slight rain showers": "rainy and cozy",
    "Moderate rain showers": "rainy and dramatic",
    "Violent rain showers": "stormy and intense",
    "Thunderstorm": "dramatic and intense",
    "Thunderstorm with slight hail": "dramatic and intense",
    "Thunderstorm with heavy hail": "extreme and dramatic",
    "Slight snowfall": "winter wonderland",
    "Moderate snowfall": "winter wonderland",
    "Heavy snowfall": "heavy winter",
}


def _classify_temperature(temp_c: float) -> str:
    if temp_c >= 35:
        return "hot"
    if temp_c >= 28:
        return "warm"
    if temp_c >= 20:
        return "pleasant"
    if temp_c >= 10:
        return "cool"
    return "cold"


def _get_time_of_day(hour: int) -> str:
    if 5 <= hour < 12:
        return "morning"
    if 12 <= hour < 17:
        return "afternoon"
    if 17 <= hour < 21:
        return "evening"
    return "night"


async def fetch_weather(latitude: float, longitude: float, city: str) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,apparent_temperature",
        "timezone": "auto",
    }

    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()

    current = data["current"]
    temp = current["temperature_2m"]
    weather_code = current["weather_code"]
    condition = WEATHER_DESCRIPTIONS.get(weather_code, "Unknown")
    hour = int(current["time"].split("T")[1].split(":")[0])

    return {
        "type": "weather",
        "city": city,
        "temperature_c": temp,
        "feels_like_c": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed_kmh": current["wind_speed_10m"],
        "condition": condition,
        "temperature_class": _classify_temperature(temp),
        "time_of_day": _get_time_of_day(hour),
        "mood": MOOD_MAP.get(condition, "neutral"),
        "summary": f"{condition} in {city}, {temp}°C (feels like {current['apparent_temperature']}°C), {_get_time_of_day(hour)}",
    }
