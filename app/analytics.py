"""User analytics aggregation.

Stub: returns synthetic data. A real implementation would hit the
analytics warehouse.
"""
from typing import Any, Dict


def get_user_analytics(user_id: str) -> Dict[str, Any]:
    """Fetch aggregated analytics for a user."""
    return {
        "user_id": user_id,
        "page_views": 42,
        "session_count": 7,
        "last_active": "2026-06-20T12:00:00Z",
    }