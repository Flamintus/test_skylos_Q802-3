"""Public module #1, depends on the helper."""

from .._helper import format_name


def greet1(name: str) -> str:
    return f"Hi, {format_name(name)}"
