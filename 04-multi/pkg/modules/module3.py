"""Concrete core logic, imports a private util only."""

from .._helper import normalize


def run_pipeline(data: str) -> str:
    return normalize(data).upper()
