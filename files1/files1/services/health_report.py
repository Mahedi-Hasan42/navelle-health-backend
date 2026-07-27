import anthropic
import json
from core.config import ANTHROPIC_API_KEY

with open("prompts/report_prompt.txt", "r") as f:
    REPORT_SYSTEM_PROMPT = f.read()

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def generate_health_report(symptom_data: dict) -> dict:
    """
    symptom_data → user এর সব symptom logs
    return       → full health report dict
    """

    user_message = f"Generate a health report for this user data: {json.dumps(symptom_data)}"

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1500,
        system=REPORT_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}]
    )

    raw = response.content[0].text

    try:
        report = json.loads(raw)
    except json.JSONDecodeError:
        report = {"error": "Could not parse report", "raw": raw}

    return report
