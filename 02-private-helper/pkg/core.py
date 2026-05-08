"""Public entrypoint, imports the private helper."""

from ._helper import format_name


def greet(name: str) -> str:
    return f"Hello, {format_name(name)}"
