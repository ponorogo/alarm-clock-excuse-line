#!/usr/bin/env python3
"""One-line excuse from a guilty alarm clock (at most 160 characters)."""

import os
from pathlib import Path

LINE = (
    "I rang once. You didn't even flinch. I've watched enough crime "
    "shows to know: whoever keeps touching the body becomes the prime suspect."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
