"""Write the empty mug text message entry to entry.txt."""

import os
from pathlib import Path

THE_SENDER = "hey. it's your chipped blue mug."
THE_COMPLAINT = "it's 3:07, I've been empty since 11, and Dave's refilled his Stanley twice"
THE_PLEA = "I'm begging. One more coffee?"
ENTRY_TEXT = f"{THE_SENDER} {THE_COMPLAINT} — {THE_PLEA}"


def main() -> None:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(base) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
