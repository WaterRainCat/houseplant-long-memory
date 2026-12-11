#!/usr/bin/env python3
"""Write the houseplant's one-line note to entry.txt."""
import os
from pathlib import Path

LINE = (
    "No apology needed, truly — I dropped my third leaf on Thursday, "
    "left it where you'd step, and I remember the date."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip()
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
