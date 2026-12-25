"""The Fridge Saw Nothing — one line for make.fun."""

import os
from pathlib import Path

LINE = (
    'By 2030 your fridge will order the oat milk, judge your 2 a.m. cheese, and still swear it never saw you.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# The line above is the whole entry; the program writes it verbatim.
