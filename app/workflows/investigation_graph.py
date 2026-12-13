from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from app.agents.log_agent import analyze_logs
from app.agents.retrieval_agent import retrieve_incidents
from app.agents.root_cause_agent import analyze_root_cause


class InvestigationState(TypedDict):
    logs: str
    question: str
    analysis: dict
    similar_incidents: list
    report: str


def log_analysis_node(state: InvestigationState):

    analysis = analyze_logs(state["logs"])

    return {"analysis": analysis}


def retrieval_node(state: InvestigationState):

    result = retrieve_incidents(state["logs"])

    return {
        "similar_incidents": result["similar_incidents"]
    }


def root_cause_node(state: InvestigationState):

    report = analyze_root_cause(
        state["logs"],
        state["similar_incidents"]
    )

    return {"report": report}


def create_investigation_graph():

    graph = StateGraph(InvestigationState)

    graph.add_node("log_analysis", log_analysis_node)
    graph.add_node("retrieval", retrieval_node)
    graph.add_node("root_cause", root_cause_node)

    graph.add_edge(START, "log_analysis")
    graph.add_edge("log_analysis", "retrieval")
    graph.add_edge("retrieval", "root_cause")
    graph.add_edge("root_cause", END)

    return graph.compile()