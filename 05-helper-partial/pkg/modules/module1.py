"""Public module that uses the shared helper."""

from .._helper import format_name


def greet1(name: str) -> str:
    return f"Hi, {format_name(name)}"
