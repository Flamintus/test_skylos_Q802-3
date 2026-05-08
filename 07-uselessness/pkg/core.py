"""Entrypoint that uses the concrete helper directly, bypassing the abstract iface."""

from .modules.module1 import normalize


def main(data: str) -> str:
    return normalize(data).upper()
