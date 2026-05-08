"""Abstract Protocol module nobody currently imports (legacy / WIP API)."""

from typing import Protocol

from .modules.module1 import normalize

_DEFAULT_NORMALIZER = normalize


class Pipeline(Protocol):
    """Marker protocol."""
