"""
Agent state definition for the LangGraph hospital receptionist.
"""

from typing import List, Optional, TypedDict

from langchain_core.messages import BaseMessage


class AgentState(TypedDict, total=False):
    """State carried through the receptionist graph."""

    session_id: str
    # Full history is supplied each HTTP request from Supabase (replace semantics).
    messages: List[BaseMessage]
    patient_name: Optional[str]
    patient_age: Optional[int]
    patient_query: Optional[str]
    ward: Optional[str]
    # collect_name | collect_age | collect_query | classify | complete
    current_step: str
    is_complete: bool
    last_reply: str
    # When True, routing from start goes straight to END (e.g. initial greeting only)
    early_exit: bool
