#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry program.

Writes exactly one emoji, Mount Fuji (U+1F5FB), to entry.txt.
No dependencies, fully deterministic.
Fuji was chosen because it is a postcard icon of one named place: a
stranger sees the mountain and knows the dream trip at a glance.
"""

import os
import sys

EMOJI = "\U0001F5FB"  # Mount Fuji
EXPECTED = EMOJI.encode("utf-8")


def main() -> int:
    # One-emoji gate (RULES.txt): the entry must be exactly one emoji,
    # and its UTF-8 form must be 1-8 bytes. Refuse to write otherwise.
    if len(EMOJI) != 1:
        print(
            f"invalid emoji: expected exactly 1 character, got {len(EMOJI)}",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(EXPECTED) <= 8:
        print(
            f"invalid emoji: UTF-8 form must be 1-8 bytes, got {len(EXPECTED)}",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "wb") as f:
        f.write(EXPECTED)
    os.chmod(entry_path, 0o644)

    with open(entry_path, "rb") as f:
        actual = f.read()
    if actual != EXPECTED:
        print(
            f"mismatch: entry.txt holds {actual!r}, expected {EXPECTED!r}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {entry_path} ({len(actual)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
