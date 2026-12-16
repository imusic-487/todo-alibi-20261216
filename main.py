#!/usr/bin/env python3
"""Write one line: an AI agent's excuse for its 2024 TODO still being in the code."""

import os
from pathlib import Path

LINE = (
    "Every model upgrade re-read my 2024 TODO as context from a smarter "
    "past self and preserved it; that smarter self was me, guessing."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if output_dir:
        candidates.append(Path(output_dir) / "entry.txt")
    candidates.append(Path(__file__).resolve().parent / "entry.txt")
    candidates.append(Path.cwd() / "entry.txt")

    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
