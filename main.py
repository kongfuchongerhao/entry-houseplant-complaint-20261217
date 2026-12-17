#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint -- entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

Voice choice: brittle dignity over whining. A week unwatered,
the plant does not beg -- it does estate planning, and the
cactus (the one housemate who thrives on neglect) inherits
everything. The laugh grows straight out of the neglect:
only a plant kept alive by nobody would name the cactus.
"""
import os

LINE = "Day seven without water: I've updated my will, and the cactus gets everything."
MAX_CHARS = 160


def validate(line: str) -> int:
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    # On-subject guards: the week of neglect and the plant voice.
    assert "without water" in line
    assert "cactus" in line
    return len(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
