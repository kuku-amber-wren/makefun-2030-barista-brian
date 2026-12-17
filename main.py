"""Entry for The Funniest 2030 Prediction in One Line.

Revised draft: moved from a generic robot-coffee line to a
specific cafe scene, a robot barista with a perfect memory and
one stubborn human flaw, so it reads like a plausible 2030
headline. Gate: one line, at most 160 characters, wholesome.
Writes /output/entry.txt.
"""

import os

MAX_CHARS = 160
ENTRY = (
    "2030: the robot barista remembers every regular's order, "
    "but still writes 'Brian' on Greg's cup, as it has since 2027."
)


def build_entry() -> str:
    """Return the prediction line, unchanged and in one breath."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: one line, 1 to 160 characters."""
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert "2030" in entry, "entry must predict 2030"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
