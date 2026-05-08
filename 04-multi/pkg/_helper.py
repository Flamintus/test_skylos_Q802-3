"""Private util: A=0, Ce=0, Ca=2 (cli + core)."""


def banner() -> None:
    print("== pkg ==")


def normalize(raw: str) -> str:
    return raw.strip().lower()
