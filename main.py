#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM -- make.fun entry.

Writes one fixed text message from an empty desk mug to
/output/entry.txt, so both grading runs produce byte-identical
output. Python standard library only.

Choices considered: a mug reporting itself missing, a mug
demanding custody of the kettle, and the chosen line -- the mug
notices the drinker's 3 PM blinking first, then trades a refill
for silence about the morning's third coffee. That bargain gives
the mug a voice: observant, dry, and slightly blackmailing.
"""

import os
from pathlib import Path

ENTRY = (
    "3pm check-in: i'm empty, you're blinking in Morse code. "
    "refill me and i'll pretend this morning's third coffee never happened."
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
