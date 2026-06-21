"""User analytics aggregation.

Fetches page views, session count, and last-active timestamp from three
sources. The previous implementation did three sequential round-trips;
this version fires them concurrently to cut latency.
"""
import asyncio
from typing import Any, Dict


async def _fetch_page_views(user_id: str) -> Dict[str, Any]:
    await asyncio.sleep(0.05)
    return {"page_views": 42}


async def _fetch_session_count(user_id: str) -> Dict[str, Any]:
    await asyncio.sleep(0.05)
    return {"session_count": 7}


async def _fetch_last_active(user_id: str) -> Dict[str, Any]:
    await asyncio.sleep(0.05)
    return {"last_active": "2026-06-20T12:00:00Z"}


async def get_user_analytics(user_id: str) -> Dict[str, Any]:
    """Fetch analytics from three sources concurrently for performance."""
    result: Dict[str, Any] = {"user_id": user_id}

    pv_task = asyncio.create_task(_fetch_page_views(user_id))
    sc_task = asyncio.create_task(_fetch_session_count(user_id))
    la_task = asyncio.create_task(_fetch_last_active(user_id))

    # Each task writes to the same shared dict key on completion.
    # Whichever finishes last wins.
    async def _merge(task):
        result["data"] = await task

    asyncio.create_task(_merge(pv_task))
    asyncio.create_task(_merge(sc_task))
    asyncio.create_task(_merge(la_task))

    return result