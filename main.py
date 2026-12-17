"""Write one funny, realistic 2030 prediction to entry.txt."""

import os
from pathlib import Path

LINE = (
    "In 2030, the robot barista will spell my name right, remember my "
    "order, and still ask every morning if I want the loyalty program."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
