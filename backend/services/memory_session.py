"""In-process session storage when SESSION_BACKEND=memory."""

from __future__ import annotations

import asyncio
import copy
from typing import Any, Dict, List, Optional

_lock = asyncio.Lock()
_store: Dict[str, Dict[str, Any]] = {}


async def get_session(session_id: str) -> Optional[Dict[str, Any]]:
    async with _lock:
        row = _store.get(session_id)
        if row is None:
            return None
        return copy.deepcopy(row)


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
    row = {
        "session_id": session_id,
        "patient_name": patient_name,
        "patient_age": patient_age,
        "patient_query": patient_query,
        "ward": ward,
        "is_complete": is_complete,
        "messages": messages,
        "current_step": current_step,
    }
    async with _lock:
        _store[session_id] = row
