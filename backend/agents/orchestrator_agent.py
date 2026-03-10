import json
import logging

from services.llm import chat_with_llm

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are the Orchestrator Agent in an AI advertising system. Your job is to analyze real-world signals (weather, news, trending topics, celebrity trends) and select the MOST RELEVANT trend for creating an advertisement for a given product category.

RULES:
1. For Food/Beverage products → prioritize weather, time-of-day mood, seasonal events, or food-related trends
2. For Fashion/Apparel products → prioritize celebrity trends, cultural events, fashion-related trending topics
3. For Electronics/Accessories products → prioritize tech trends, events, gadget-related news
4. Pick the single STRONGEST contextual signal that would make the most compelling advertisement
5. Consider regional relevance (Tamil Nadu / India context)

You MUST respond with ONLY valid JSON in this exact format, no other text:
{
    "selected_trend": "brief description of the chosen trend",
    "trend_source": "weather | news | google_trends | celebrity",
    "reason": "why this trend is most relevant for the product category",
    "mood": "the emotional mood this trend evokes for advertising",
    "seasonal_context": "any seasonal or time-based context",
    "ad_angle": "suggested advertising angle based on this trend"
}"""


def _build_user_prompt(pulse_data: dict, product_category: str, campaign_goal: str | None) -> str:
    signals = pulse_data.get("signals", {})
    city = pulse_data.get("location", {}).get("city", "Unknown")

    parts = [
        f"Product Category: {product_category}",
        f"Location: {city}",
    ]

    if campaign_goal:
        parts.append(f"Campaign Goal: {campaign_goal}")

    parts.append("\n--- REAL-WORLD SIGNALS ---\n")

    # Weather
    weather = signals.get("weather", {})
    if weather.get("condition"):
        parts.append(f"WEATHER: {weather['summary']}")
        parts.append(f"  Mood: {weather.get('mood', 'N/A')}")
        parts.append(f"  Time of day: {weather.get('time_of_day', 'N/A')}")

    # News
    news = signals.get("news", {})
    if news.get("available"):
        parts.append(f"\nNEWS ({news.get('region', 'India')}):")
        for article in news.get("articles", [])[:5]:
            parts.append(f"  - {article['title']}")

    # Google Trends
    trends = signals.get("google_trends", {})
    if trends.get("available"):
        parts.append(f"\nGOOGLE TRENDS ({trends.get('region', 'India')}):")
        parts.append(f"  Topics: {', '.join(trends.get('trending_topics', [])[:7])}")

    # Celebrity
    celeb = signals.get("celebrity", {})
    if celeb.get("available"):
        parts.append("\nCELEBRITY TRENDS:")
        for c in celeb.get("celebrities", [])[:3]:
            titles = ", ".join(t["name"] for t in c.get("recent_titles", [])[:2])
            parts.append(f"  - {c['name']}: {titles}")

    parts.append("\n--- END SIGNALS ---")
    parts.append("\nAnalyze these signals and select the BEST trend for advertising this product. Respond with JSON only.")

    return "\n".join(parts)


def _parse_llm_response(response: str) -> dict:
    # Try to extract JSON from the response
    response = response.strip()

    # Handle markdown code blocks
    if "```json" in response:
        response = response.split("```json")[1].split("```")[0].strip()
    elif "```" in response:
        response = response.split("```")[1].split("```")[0].strip()

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        # Try to find JSON object in the response
        start = response.find("{")
        end = response.rfind("}") + 1
        if start != -1 and end > start:
            try:
                return json.loads(response[start:end])
            except json.JSONDecodeError:
                pass

    # Fallback if parsing fails
    return {
        "selected_trend": "Unable to parse LLM response",
        "trend_source": "unknown",
        "reason": response[:200],
        "mood": "neutral",
        "seasonal_context": "",
        "ad_angle": "",
        "_raw_response": response,
    }


async def run_orchestrator_agent(
    pulse_data: dict,
    product_category: str,
    campaign_goal: str | None = None,
) -> dict:
    """
    Orchestrator Agent — analyzes pulse signals via LLM and selects
    the most relevant trend for the product + category.
    """
    user_prompt = _build_user_prompt(pulse_data, product_category, campaign_goal)

    logger.info("Orchestrator Agent: sending signals to LLM for analysis")
    raw_response = await chat_with_llm(SYSTEM_PROMPT, user_prompt)
    logger.info("Orchestrator Agent: received LLM response")

    decision = _parse_llm_response(raw_response)

    return {
        "agent": "orchestrator_agent",
        "product_category": product_category,
        "campaign_goal": campaign_goal,
        "decision": decision,
    }
