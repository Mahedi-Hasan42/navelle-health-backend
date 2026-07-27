Navelle Health — AI Backend

The AI backend powering Navelle Health, a women's health app focused on menopause and perimenopause support. At its core is Mennie, an AI health companion designed to understand what someone going through this stage is actually experiencing — not just serve up generic advice.

✨ Features
Mennie AI Chat Companion — Warm, science-backed conversations about symptoms like hot flashes, mood swings, sleep issues, and brain fog, personalized using each user's own symptom history.
Personalized Health Insights — Turns logged symptom data into short, friendly, trend-aware insights (e.g. "Hot flashes down 15% this week — keep it up!").
AI Health Report Generator — Produces a structured wellness report with a health score, summary, symptom breakdown, and recommended actions.
Smart Goal Suggestions — Generates 3 realistic, measurable, menopause-specific goals based on user patterns.
Admin Analytics — Most-asked topics, symptom distribution, and usage stats for the team.
🧱 Tech Stack
Layer	Technology
API Framework	FastAPI (Python)
AI Reasoning	Anthropic Claude Opus
Database	PostgreSQL + SQLAlchemy
Caching	Redis
Prompting	Feature-specific, carefully engineered system prompts
⚙️ How It Works
A user logs symptoms or chats in the app.
The backend builds a structured prompt using the user's data.
Claude generates a response based on the feature-specific system prompt.
The response is returned as clean, structured output — a chat reply, insight card, report, or goal set.
The interaction is logged to the user's history for future personalization.
🩺 Responsible AI in Healthcare

Building AI for healthcare comes with real responsibility. Every response from Mennie is:

Framed as supportive guidance, never a medical diagnosis
Paired with clear reminders to consult a doctor for medical concerns
Grounded in the user's own logged data rather than generic assumptions.
