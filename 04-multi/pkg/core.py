"""CLI entrypoint: imports core, _utils and both adapters."""

from ._helper import banner
from .modules.module1 import save
from .modules.module2 import fetch
from .modules.module3 import run_pipeline


def main() -> None:
    banner()
    data = fetch("https://example.org")
    out = run_pipeline(data)
    save(out)
