import anthropic
import os
from core.config import ANTHROPIC_API_KEY

# Load system prompt
with open("prompts/mennie_system.txt", "r") as f:
    MENNIE_SYSTEM_PROMPT = f.read()

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def chat_with_mennie(user_message: str, chat_history: list, symptom_context: dict = None) -> str:
    """
    user_message     → user এর current message
    chat_history     → আগের messages [{role, content}]
    symptom_context  → user এর symptom data (optional)
    """

    # Symptom context থাকলে system prompt এ যোগ করো
    system = MENNIE_SYSTEM_PROMPT
    if symptom_context:
        system += f"\n\nUser's recent symptom data:\n{symptom_context}"

    # Chat history + নতুন message একসাথে
    messages = chat_history + [{"role": "user", "content": user_message}]

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1000,
        system=system,
        messages=messages
    )

    return response.content[0].text
