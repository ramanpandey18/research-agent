# backend/agents/planner.py
import os
from groq import Groq
from dotenv import load_dotenv

# Go up two levels from agents/ to find .env
load_dotenv(os.path.join(os.path.dirname(__file__), "../../.env"))

client = Groq(api_key=os.environ["GROQ_API_KEY"])


def planner(state: dict) -> dict:
    """
    Agent 1 — Planner
    Takes the user query and breaks it into
    3 focused sub-questions for the researcher.
    """
    print(f"\n[Planner] Breaking down: '{state['query']}'")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a research planner. Respond with exactly 3 numbered sub-questions, nothing else. No intro text."
            },
            {
                "role": "user",
                "content": f"Break this research topic into 3 focused sub-questions:\n\n{state['query']}"
            }
        ]
    )

    raw = response.choices[0].message.content.strip()
    print(f"[Planner] Raw output:\n{raw}")

    # Parse "1. question" → clean list
    lines = [l.strip() for l in raw.split("\n") if l.strip()]
    sub_questions = []
    for line in lines:
        # Remove "1." or "1)" or "1:" prefixes
        if line and line[0].isdigit():
            line = line[2:].strip()
        sub_questions.append(line)

    print(f"[Planner] Sub-questions: {sub_questions}")
    return {**state, "sub_questions": sub_questions}