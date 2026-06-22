# backend/agents/researcher.py
import os
from groq import Groq
from dotenv import load_dotenv
from duckduckgo_search import DDGS

load_dotenv(os.path.join(os.path.dirname(__file__), "../../.env"))

client = Groq(api_key=os.environ["GROQ_API_KEY"])


def researcher(state: dict) -> dict:
    """
    Agent 2 — Researcher
    For each sub-question:
      1. Searches DuckDuckGo (free, no API key needed)
      2. Summarizes top results using LLM
    """
    all_results = []

    for i, question in enumerate(state["sub_questions"]):
        print(f"\n[Researcher] Searching ({i+1}/{len(state['sub_questions'])}): {question[:60]}...")

        # --- DuckDuckGo Search ---
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(question, max_results=4))
        except Exception as e:
            print(f"[Researcher] Search failed: {e}")
            results = []

        if not results:
            all_results.append(f"### {question}\nNo search results found.")
            continue

        # Format results for LLM
        snippets = "\n".join(
            f"- {r.get('title', '')}: {r.get('body', '')}"
            for r in results
        )

        # --- Summarize with Groq ---
        summary = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a research analyst. Summarize search results accurately and concisely. Be specific with facts and numbers."
                },
                {
                    "role": "user",
                    "content": f"""Question: {question}

Search Results:
{snippets}

Write a 3-4 sentence summary with the most important facts."""
                }
            ]
        ).choices[0].message.content.strip()

        all_results.append(f"### {question}\n{summary}")
        print(f"[Researcher] Summarized ✓")

    return {**state, "search_results": all_results}