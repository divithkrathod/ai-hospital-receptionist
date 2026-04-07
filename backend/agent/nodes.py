"""
LangGraph node functions for the hospital receptionist agent.
"""

import logging
import re
from typing import Any, Dict, List

from langchain_core.messages import BaseMessage, HumanMessage
from backend.agent.prompts import (
    AI_FALLBACK_REPLY,
    ASK_QUERY_PROMPT,
    CLASSIFY_WARD_PROMPT,
    GREETING_PROMPT,
    SUMMARY_PROMPT_TEMPLATE,
    get_ask_age_prompt,
)
from backend.agent.state import AgentState

logger = logging.getLogger(__name__)


def _latest_human_text(messages: List[BaseMessage]) -> str:
    for m in reversed(messages):
        if isinstance(m, HumanMessage):
            content = m.content
            if isinstance(content, str):
                return content
            if isinstance(content, list):
                parts = []
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "text":
                        parts.append(block.get("text", ""))
                return "".join(parts)
    return ""


WARD_CANONICAL = {
    "general ward": "General Ward",
    "emergency ward": "Emergency Ward",
    "mental health ward": "Mental Health Ward",
}


def _normalize_ward(raw: str) -> str:
    s = (raw or "").strip().lower()
    s = re.sub(r"^[\"']|[\"']$", "", s)
    for key, canonical in WARD_CANONICAL.items():
        if key in s or s == key.replace(" ", ""):
            return canonical
    for canonical in WARD_CANONICAL.values():
        if canonical.lower() == s:
            return canonical
    return "General Ward"


def start_node(state: AgentState) -> Dict[str, Any]:
    messages = state.get("messages") or []
    text = _latest_human_text(messages).strip().lower()

    if text in ("", "start", "__greeting__") and not state.get("patient_name"):
        return {
            "last_reply": GREETING_PROMPT,
            "current_step": "collect_name",
            "early_exit": True,
        }

    if state.get("current_step") == "complete" and state.get("is_complete"):
        return {
            "early_exit": True,
            "last_reply": state.get("last_reply")
            or "Your details are on file. Someone will be with you shortly.",
        }

    return {"early_exit": False}


def collect_name_node(state: AgentState) -> Dict[str, Any]:
    text = _latest_human_text(state.get("messages") or [])
    if text.strip().lower() in ("start", "__greeting__"):
        return {
            "last_reply": "Could you tell me your name, please?",
            "current_step": "collect_name",
        }
    if not text.strip():
        return {
            "last_reply": "May I have your full name, please?",
            "current_step": "collect_name",
        }

    # Simple heuristic extraction based on first capitalized words
    try:
        words = [w for w in re.split(r"\s+", text.strip()) if w]
        capitalized = [w for w in words if w[0].isalpha() and w[0].isupper()]
        if not capitalized:
            return {
                "last_reply": "I didn't quite catch that — how should I address you?",
                "current_step": "collect_name",
            }
        name = " ".join(capitalized[:3])
        return {
            "patient_name": name,
            "current_step": "collect_age",
            "last_reply": get_ask_age_prompt(name),
        }
    except Exception:
        logger.exception("collect_name_node failed")
        return {
            "last_reply": AI_FALLBACK_REPLY,
            "current_step": "collect_name",
        }


def collect_age_node(state: AgentState) -> Dict[str, Any]:
    text = _latest_human_text(state.get("messages") or [])
    if not text.strip():
        return {
            "last_reply": "Please share your age (a number) and whether this is routine or urgent.",
            "current_step": "collect_age",
        }

    try:
        digits = re.findall(r"-?\d+", text)
        age_val: int | None = None
        if digits:
            age_val = int(digits[0])
        if age_val is None or age_val < 1 or age_val > 120:
            return {
                "last_reply": "Could you give a valid age between 1 and 120?",
                "current_step": "collect_age",
            }
        return {
            "patient_age": age_val,
            "current_step": "collect_query",
            "last_reply": ASK_QUERY_PROMPT,
        }
    except Exception:
        logger.exception("collect_age_node failed")
        return {
            "last_reply": AI_FALLBACK_REPLY,
            "current_step": "collect_age",
        }


def collect_query_node(state: AgentState) -> Dict[str, Any]:
    text = _latest_human_text(state.get("messages") or [])
    if not text.strip():
        return {
            "last_reply": "What symptoms or concern should we note?",
            "current_step": "collect_query",
        }
    return {
        "patient_query": text.strip(),
        "current_step": "classify",
        "last_reply": "One moment — I'll note the right area for you.",
    }


def classify_ward_node(state: AgentState) -> Dict[str, Any]:
    query = state.get("patient_query") or ""
    name = state.get("patient_name") or "Patient"
    age = state.get("patient_age")
    if age is None:
        age = 0

    try:
        lower_q = query.lower()
        if any(k in lower_q for k in ["injury", "bleeding", "chest pain", "unconscious", "emergency"]):
            ward = "Emergency Ward"
        elif any(k in lower_q for k in ["anxiety", "depression", "mental", "psychiatry"]):
            ward = "Mental Health Ward"
        else:
            ward = "General Ward"

        summary_reply = SUMMARY_PROMPT_TEMPLATE.format(
            patient_name=name,
            patient_age=age,
            patient_query=query,
            ward=ward,
        )

        return {
            "ward": ward,
            "current_step": "complete",
            "is_complete": True,
            "last_reply": summary_reply,
        }
    except Exception:
        logger.exception("classify_ward_node failed")
        ward = "General Ward"
        return {
            "ward": ward,
            "current_step": "complete",
            "is_complete": True,
            "last_reply": AI_FALLBACK_REPLY,
        }
