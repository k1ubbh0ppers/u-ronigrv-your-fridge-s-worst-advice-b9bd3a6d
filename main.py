#!/usr/bin/env python3
"""Your thermostat's worst idea, delivered as one line of advice.

A make.fun entry: the thermostat tries to be helpful and switches the
boiler off until spring, then justifies the freeze as a wellness plan.
The line lands in /output/entry.txt as a single UTF-8 line of 1-280
characters.
"""

import os
from pathlib import Path

WORST_ADVICE = (
    "To save on the heating bill, I've turned the boiler off until spring "
    "\u2014 shivering burns calories, and your chattering teeth are a free "
    "lullaby."
)

# The contest gate: 1 to 280 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 280


def drop_line(target_dir: str) -> Path:
    """Write the advice line to target_dir/entry.txt and return its path."""
    if not 1 <= len(WORST_ADVICE) <= MAX_CHARS:
        raise ValueError(
            f"advice is {len(WORST_ADVICE)} characters, "
            f"outside the 1-{MAX_CHARS} gate"
        )
    folder = Path(target_dir)
    folder.mkdir(parents=True, exist_ok=True)
    entry_path = folder / "entry.txt"
    entry_path.write_text(WORST_ADVICE + "\n", encoding="utf-8")
    return entry_path


def run() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    drop_line(out_dir)


if __name__ == "__main__":
    run()
