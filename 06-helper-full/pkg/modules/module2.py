"""Public module #2, depends on the helper."""

from .._helper import format_name


def greet2(name: str) -> str:
    return f"Hello, {format_name(name)}"
