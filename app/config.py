"""Application configuration loaded from environment variables.

All values are optional so the service can boot in development without
a full observability stack. The intent is graceful degradation.
"""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Runtime settings for the service."""

    sentry_dsn: str | None
    log_level: str
    api_key: str | None


def load_settings() -> Settings:
    """Read settings from the environment with safe defaults."""
    return Settings(
        sentry_dsn=os.environ.get("SENTRY_DSN") or None,
        log_level=os.environ.get("LOG_LEVEL", "INFO"),
        api_key=os.environ.get("API_KEY") or None,
    )