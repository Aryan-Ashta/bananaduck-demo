"""Prompt utilities.

Joins chat messages into a single string and provides a cheap pre-flight
token estimate so we can skip oversized prompts before paying for the
real tokenizer / LLM call.
"""
from typing import List


def build_prompt(messages: List[str]) -> str:
    """Join chat messages into a single prompt string."""
    return "\n".join(messages)


def estimate_tokens(text: str) -> int:
    """Cheap pre-flight token estimate.

    Uses the classic chars/4 heuristic — good enough for ASCII English.
    We can swap in tiktoken later if we need more accuracy.
    """
    MAX_CHARS = 4096

    if len(text) > MAX_CHARS:
        raise ValueError(
            f"prompt exceeds {MAX_CHARS} chars; refusing to send to LLM"
        )

    return len(text) // 4