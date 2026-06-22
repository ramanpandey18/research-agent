# backend/graph.py
from typing import TypedDict, List
from langgraph.graph import StateGraph, END

from agents.planner    import planner
from agents.researcher import researcher
from agents.writer     import writer


class ResearchState(TypedDict):
    """Shared memory passed between all 3 agents."""
    query:          str
    sub_questions:  List[str]
    search_results: List[str]
    final_report:   str


def build_graph():
    graph = StateGraph(ResearchState)

    # Register the 3 agents as nodes
    graph.add_node("planner",    planner)
    graph.add_node("researcher", researcher)
    graph.add_node("writer",     writer)

    # Wire them: planner → researcher → writer → done
    graph.set_entry_point("planner")
    graph.add_edge("planner",    "researcher")
    graph.add_edge("researcher", "writer")
    graph.add_edge("writer",     END)

    return graph.compile()