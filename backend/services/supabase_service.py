"""
Supabase persistence for patient session state.
"""

import asyncio
import logging
from typing import Any, Dict, List, Optional

from supabase import Client, create_client

from backend import config

logger = logging.getLogger(__name__)

_client: Optional[Client] = None


def _get_client() -> Client:
    global _client
    if _client is None:
        _client = create_client(config.SUPABASE_URL, config.SUPABASE_SERVICE_KEY)
    return _client


async def _with_timeout(coro):
    try:
        return await asyncio.wait_for(coro, timeout=config.DB_OPERATION_TIMEOUT_SEC)
    except asyncio.TimeoutError:
        logger.error("Supabase call timed out after %ss", config.DB_OPERATION_TIMEOUT_SEC)
        raise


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

    def _upsert() -> None:
        try:
            client = _get_client()
            client.table("patient_sessions").upsert(
                row,
                on_conflict="session_id",
            ).execute()
        except Exception as e:
            logger.exception("save_session failed for session_id=%s: %s", session_id, e)
            raise

    await _with_timeout(asyncio.to_thread(_upsert))


async def get_session(session_id: str) -> Optional[Dict[str, Any]]:
    def _select() -> Optional[Dict[str, Any]]:
        try:
            client = _get_client()
            res = (
                client.table("patient_sessions")
                .select("*")
                .eq("session_id", session_id)
                .limit(1)
                .execute()
            )
            if res.data and len(res.data) > 0:
                return res.data[0]
            return None
        except Exception as e:
            logger.exception("get_session failed for session_id=%s: %s", session_id, e)
            raise

    return await _with_timeout(asyncio.to_thread(_select))
