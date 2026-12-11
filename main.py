"""One-line popup for the make.fun bounty
"Restart Required to Update: The Honest One-Line Popup".

Writes exactly one line to /output/entry.txt (honoring MAKEFUN_OUTPUT_DIR when set)
and prints the same line to stdout.
"""
import os
from pathlib import Path

LINE = (
    "Restart required. Your computer has completed the update side quest. "
    "Reward: losing all your unsaved work. Press F to pay respects."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("wb") as fh:
        fh.write((LINE + "\n").encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
