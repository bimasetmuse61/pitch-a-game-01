"""Pitch a Game in One Line.

Writes a single 140-characters-or-fewer game pitch to /output/entry.txt.
Deterministic: the pitch is a fixed string, standard library only.
"""

import os

PITCH = (
    "LIGHTKEEPER: each night you choose which ships your lighthouse saves "
    "\u2014 and the ships you let sink wash ashore as your neighbors."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 140, f"pitch length {len(text)} out of range"
    assert "\n" not in text, "pitch must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
