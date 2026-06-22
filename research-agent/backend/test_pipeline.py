# backend/test_pipeline.py
import sys
import os

# Make sure backend/ is in path
sys.path.insert(0, os.path.dirname(__file__))

from graph import build_graph

print("Building agent graph...")
graph = build_graph()

print("Running pipeline...\n")
result = graph.invoke({
    "query":          "Impact of AI on software engineering jobs in 2025",
    "sub_questions":  [],
    "search_results": [],
    "final_report":   ""
})

print("\n" + "="*60)
print("FINAL REPORT:")
print("="*60)
print(result["final_report"])
print("="*60)
print(f"\nSub-questions used: {result['sub_questions']}")