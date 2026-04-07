"""
HTTP webhook delivery to relay.app (or any RELAY_WEBHOOK_URL).
"""

import asyncio
import logging
from datetime import datetime, timezone

import httpx

from backend import config

logger = logging.getLogger(__name__)


async def send_webhook(
    patient_name: str,
    patient_age: int,
    patient_query: str,
    ward: str,
) -> None:
    """
    POST patient summary to RELAY_WEBHOOK_URL.
    Does not raise on failure — logs and returns.
    """
    if not (config.RELAY_WEBHOOK_URL or "").strip():
        return

    payload = {
        "patient_name": patient_name,
        "patient_age": patient_age,
        "patient_query": patient_query,
        "ward": ward,
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    }
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(
                config.RELAY_WEBHOOK_URL,
                json=payload,
                headers={"Content-Type": "application/json"},
            )
            if 200 <= resp.status_code < 300:
                logger.info(
                    "Webhook delivered successfully: status=%s", resp.status_code
                )
            else:
                logger.warning(
                    "Webhook returned non-success: status=%s body=%s",
                    resp.status_code,
                    resp.text[:500],
                )
    except Exception as e:
        logger.exception("Webhook delivery failed: %s", e)


def fire_webhook_task(
    patient_name: str,
    patient_age: int,
    patient_query: str,
    ward: str,
) -> asyncio.Task:
    """Schedule webhook send (fire-and-forget from route handlers)."""
    return asyncio.create_task(
        send_webhook(patient_name, patient_age, patient_query, ward)
    )
