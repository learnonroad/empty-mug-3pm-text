"""Write the empty mug text message entry to entry.txt."""

import os
from pathlib import Path

SENDER = "hey. it's your chipped blue mug."
COMPLAINT = "it's 3:07, I've been empty since 11, and Dave's refilled his Stanley twice"
PLEA = "I'm begging. One more coffee?"


def entry_text() -> str:
    return f"{SENDER} {COMPLAINT} — {PLEA}"


def main() -> None:
    text = entry_text()
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(base) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
