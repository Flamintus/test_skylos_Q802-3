"""Public module that also uses the shared helper."""

from .._helper import format_name


def greet2(name: str) -> str:
    return f"Hello, {format_name(name)}"
