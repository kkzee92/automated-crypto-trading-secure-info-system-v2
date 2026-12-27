"""Structured audit logging for signals, risk decisions, and system events.
Never log secrets or sensitive data.
"""
import structlog
from datetime import datetime
from typing import Any, Dict

log = structlog.get_logger()

def log_event(event_type: str, details: Dict[str, Any]) -> None:
    """Log a structured audit event."""
    payload = {
        "event": event_type,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        **details,
    }
    log.info("audit", **payload)
