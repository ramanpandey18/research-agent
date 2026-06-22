# backend/agents/writer.py
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "../../.env"))

client = Groq(api_key=os.environ["GROQ_API_KEY"])


def writer(state: dict) -> dict:
    """
    Agent 3 — Writer
    Takes all research summaries and produces
    a clean, structured markdown report.
    """
    print(f"\n[Writer] Synthesizing final report...")

    research_text = "\n\n".join(state["search_results"])

    report = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a professional report writer. Write clear, structured, insightful reports in markdown format."
            },
            {
                "role": "user",
                "content": f"""Write a comprehensive research report on: "{state['query']}"

Use this research data:
{research_text}

Format the report EXACTLY like this:
# [Descriptive Title]

## Executive Summary
(2-3 sentences overview of the entire topic)

## Key Findings

### Finding 1: [title]
(2-3 sentences)

### Finding 2: [title]
(2-3 sentences)

### Finding 3: [title]
(2-3 sentences)

## Analysis
(3-4 sentences synthesizing what the findings mean together)

## Conclusion
(2-3 sentences with key takeaway)
"""
            }
        ]
    ).choices[0].message.content.strip()

    print(f"[Writer] Report complete ✓")
    return {**state, "final_report": report}