"""Concrete helper, imported by core and _iface."""


def normalize(raw: str) -> str:
    return raw.strip().lower()
