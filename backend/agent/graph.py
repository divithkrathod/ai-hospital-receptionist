"""
LangGraph StateGraph definition for the hospital receptionist.
"""

from typing import Any, Dict

from langgraph.graph import END, StateGraph

from backend.agent.nodes import (
    classify_ward_node,
    collect_age_node,
    collect_name_node,
    collect_query_node,
    start_node,
)
from backend.agent.state import AgentState


def route_from_start(state: AgentState) -> Any:
    """
    Route from the entry node based on early_exit, completion, and current_step.
    One user message runs exactly one collection node (then END), except
    collect_query which chains into classify_ward in the same invocation.
    """
    if state.get("early_exit"):
        return END
    if state.get("current_step") == "complete" or state.get("is_complete"):
        return END
    step = state.get("current_step") or "collect_name"
    if step == "collect_name":
        return "collect_name"
    if step == "collect_age":
        return "collect_age"
    if step == "collect_query":
        return "collect_query"
    return END


def _route_map() -> Dict[Any, str]:
    return {
        "collect_name": "collect_name",
        "collect_age": "collect_age",
        "collect_query": "collect_query",
        END: END,
    }


workflow = StateGraph(AgentState)

workflow.add_node("start", start_node)
workflow.add_node("collect_name", collect_name_node)
workflow.add_node("collect_age", collect_age_node)
workflow.add_node("collect_query", collect_query_node)
workflow.add_node("classify_ward", classify_ward_node)

workflow.set_entry_point("start")

workflow.add_conditional_edges(
    "start",
    route_from_start,
    _route_map(),
)

# One collection step per message; then re-entry on the next HTTP request
workflow.add_edge("collect_name", END)
workflow.add_edge("collect_age", END)

# Chief complaint → classification in the same graph run (spec: chain to classify)
workflow.add_edge("collect_query", "classify_ward")
workflow.add_edge("classify_ward", END)

# No checkpointer: each HTTP request supplies full session state from session_store.
compiled_graph = workflow.compile()
