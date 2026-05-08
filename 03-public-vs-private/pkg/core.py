"""CLI dispatcher importing two helpers identical in shape but different name visibility."""

from ._helper import print_private_banner
from .modules.module1 import print_public_banner


def main() -> None:
    print_private_banner()
    print_public_banner()
