#!/usr/bin/env python3
"""The Easiest Bounty in the World — one-word entry.

Writes the entry word, exactly as-is, to /output/entry.txt with no
trailing newline, then re-reads the file and verifies it byte-for-byte.
"""

import os

ENTRY = "Petrichor"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks on the entry itself.
    assert ENTRY, "entry must not be empty"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must contain no newline"
    # The bounty asks for a single word, so reject multi-word entries
    # (e.g. "Petrichor rain") even though they would still write fine.
    assert len(ENTRY.split()) == 1, "entry must be exactly one word"
    assert len(ENTRY.encode("utf-8")) == 9, "entry must be exactly 9 bytes"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    # Re-read and verify byte-for-byte.
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "written file does not match entry byte-for-byte"
    assert len(data) == 9, "written file must be exactly 9 bytes"
    assert oct(os.stat(OUTPUT_PATH).st_mode & 0o777) == "0o644", "file mode must be 0644"

    print(f"Wrote {len(data)} bytes to {OUTPUT_PATH}: {ENTRY!r}")


if __name__ == "__main__":
    main()
