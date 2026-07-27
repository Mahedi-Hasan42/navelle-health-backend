import anthropic
import json
from core.config import ANTHROPIC_API_KEY

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

GOAL_SYSTEM_PROMPT = """
You are a health goal advisor for Navelle, a menopause health app.

Based on the user's symptom patterns, suggest 3 personalized health goals.

Return ONLY a JSON array:
[
  {
    "title": "<goal title>",
    "description": "<why this goal>",
    "metric": "<what to measure>",
    "target": "<target value>",
    "timeframe": "<e.g. 2 weeks>"
  }
]

Goals should be realistic, measurable, and menopause-specific.
"""


def suggest_goals(symptom_data: dict) -> list:
    """
    symptom_data → user এর symptom history
    return       → list of suggested goals
    """

    user_message = f"Suggest health goals based on: {json.dumps(symptom_data)}"

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1000,
        system=GOAL_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}]
    )

    raw = response.content[0].text

    try:
        goals = json.loads(raw)
    except json.JSONDecodeError:
        goals = []

    return goals
