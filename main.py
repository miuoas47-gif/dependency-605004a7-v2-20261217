#!/usr/bin/env python3
"""Write the one-line entry for make.fun's "Just One More Dependency"."""

import os
from pathlib import Path

LINE = (
    "I need one more dependency, `is-true`, because I can sound "
    "completely confident on my own — I'd just like a second opinion."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
