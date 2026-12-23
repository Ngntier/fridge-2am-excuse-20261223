"""Emit the fridge's 2 AM excuse as a single entry line."""

import os
from pathlib import Path

EXCUSE = "I defrosted my conscience; it ate everything, then apologised in condensation."


def destination() -> Path:
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return root / "entry.txt"


def check_excuse() -> None:
    # The bounty caps the excuse below fifteen words on one line.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 100
    assert len(EXCUSE.split()) < 15


def main() -> None:
    check_excuse()
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
