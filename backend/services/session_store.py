"""Persistence: memory or Supabase (SESSION_BACKEND)."""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from backend import config
from backend.services import memory_session, supabase_service


async def get_session(session_id: str) -> Optional[Dict[str, Any]]:
    if config.SESSION_BACKEND == "memory":
        return await memory_session.get_session(session_id)
    return await supabase_service.get_session(session_id)


async def save_session(
    session_id: str,
    patient_name: Optional[str],
    patient_age: Optional[int],
    patient_query: Optional[str],
    ward: Optional[str],
    is_complete: bool,
    messages: List[Dict[str, Any]],
    current_step: str,
) -> None:
    if config.SESSION_BACKEND == "memory":
        await memory_session.save_session(
            session_id=session_id,
            patient_name=patient_name,
            patient_age=patient_age,
            patient_query=patient_query,
            ward=ward,
            is_complete=is_complete,
            messages=messages,
            current_step=current_step,
        )
        return
    await supabase_service.save_session(
        session_id=session_id,
        patient_name=patient_name,
        patient_age=patient_age,
        patient_query=patient_query,
        ward=ward,
        is_complete=is_complete,
        messages=messages,
        current_step=current_step,
    )
