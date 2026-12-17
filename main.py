"""Write one funny excuse for being late to work to entry.txt."""

import os
from pathlib import Path

LINE = "Sorry I'm late: my GPS said 'recalculating' so many times I thought it was my manager giving feedback."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
