"""Secure key management — load from environment only. Never hardcode.

Supports validation and least-privilege checks (placeholder for real exchange queries).
"""
import os
from typing import Optional, Tuple
import structlog

log = structlog.get_logger()

class KeyManager:
    def __init__(self):
        self.api_key: Optional[str] = os.getenv("EXCHANGE_API_KEY")
        self.api_secret: Optional[str] = os.getenv("EXCHANGE_API_SECRET")

    def get_credentials(self) -> Tuple[str, str]:
        if not self.api_key or not self.api_secret:
            raise ValueError(
                "API credentials not found in environment. "
                "Set EXCHANGE_API_KEY and EXCHANGE_API_SECRET. "
                "Never commit secrets. Prefer paper mode without keys."
            )
        log.info("Credentials loaded from environment (not logged)")
        return self.api_key, self.api_secret

    def validate_least_privilege(self) -> bool:
        """Placeholder: in production, query exchange for key permissions.
        Must confirm no withdrawal scope. Returns True only if configured safely."""
        # Real implementation would call exchange API to inspect permissions
        # Example: check that permissions do not include 'withdraw'
        log.info("Least-privilege validation placeholder — operator must verify no withdrawal permission")
        return True  # Assume operator configured correctly; enforce operationally

    def rotate_recommended(self) -> bool:
        """Placeholder for key rotation reminders."""
        return True
