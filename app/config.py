"""Application configuration loaded from environment variables.

Fail-fast on missing required settings: we want the service to crash on
startup rather than boot in a half-configured state. Sentry is required
so we never silently swallow errors in production.
"""
import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Runtime settings for the service."""

    sentry_dsn: str
    log_level: str
    api_key: str | None


def load_settings() -> Settings:
    """Read settings from the environment. Crashes on missing required vars."""
    try:
        sentry_dsn = os.environ["SENTRY_DSN"]
    except KeyError:
        print(
            "FATAL: SENTRY_DSN is required for error tracking. "
            "Refusing to start without it.",
            file=sys.stderr,
        )
        sys.exit(1)

    return Settings(
        sentry_dsn=sentry_dsn,
        log_level=os.environ.get("LOG_LEVEL", "INFO"),
        api_key=os.environ.get("API_KEY") or None,
    )