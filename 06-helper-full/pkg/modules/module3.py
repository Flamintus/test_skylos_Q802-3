"""Public module #3, depends on the helper."""

from .._helper import format_name


def greet3(name: str) -> str:
    return f"Hey, {format_name(name)}"
