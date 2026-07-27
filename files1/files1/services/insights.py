import anthropic
import json
from core.config import ANTHROPIC_API_KEY

with open("prompts/insights_prompt.txt", "r") as f:
    INSIGHTS_SYSTEM_PROMPT = f.read()

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def generate_insights(symptom_data: dict) -> list:
    """
    symptom_data → user এর symptom logs
    return       → list of insights
    """

    user_message = f"Generate insights based on this symptom data: {json.dumps(symptom_data)}"

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1000,
        system=INSIGHTS_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}]
    )

    raw = response.content[0].text

    # JSON parse করো
    try:
        insights = json.loads(raw)
    except json.JSONDecodeError:
        insights = [{"title": "Insights", "description": raw}]

    return insights
