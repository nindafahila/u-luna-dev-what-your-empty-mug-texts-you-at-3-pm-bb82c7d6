#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM -- make.fun entry.

Writes one text message from an empty desk mug, begging for a refill,
to /output/entry.txt. The line is fixed, so both grading runs produce
byte-identical output. Python 3.13, standard library only.

Candidates considered while writing it:
- a mug filing a missing-coffee report with the desk lamp;
- a mug threatening to join the water bottle's union;
- the chosen one, because "one more email" is the exact lie every
  desk worker tells at 3 PM, and the mug has clearly been timing it.
"""

import os
from pathlib import Path

ENTRY = (
    "u up? it's 3pm, i'm bone dry, and your 'one more email' "
    "has lasted two hours. refill me before i haunt the keyboard."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
