"""Prompt utilities.

Currently just joins chat messages into a single string.
Token estimation is intentionally not implemented yet.
"""
from typing import List


def build_prompt(messages: List[str]) -> str:
    """Join chat messages into a single prompt string."""
    return "\n".join(messages)