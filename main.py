"""Write one funny excuse for being late to work to entry.txt."""

import os
from pathlib import Path

LINE = "Sorry I'm late — my alarm and I had a disagreement, and it won by staying silent."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
