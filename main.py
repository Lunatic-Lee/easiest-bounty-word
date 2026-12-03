"""The Easiest Bounty in the World — entry writer.

Writes the single-word entry to /output/entry.txt and verifies it
byte-for-byte before reporting success.
"""

from pathlib import Path

ENTRY = "Petrichor"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to /output/entry.txt and verify it round-trips exactly."""
    # The bounty wants exactly one word: no empties, no surrounding
    # whitespace, no line breaks, and no extra words hiding inside.
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must not contain a newline"
    assert len(ENTRY.split()) == 1, "ENTRY must be exactly one word"
    assert len(ENTRY.encode("utf-8")) == 9, (
        f"ENTRY must be exactly 9 bytes in UTF-8, got {len(ENTRY.encode('utf-8'))} for {ENTRY!r}"
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))
    OUTPUT_PATH.chmod(0o644)

    # Read it back and compare byte for byte so a silent write failure
    # cannot slip through unnoticed.
    actual = OUTPUT_PATH.read_bytes()
    expected = ENTRY.encode("utf-8")
    assert actual == expected, f"round-trip mismatch: wrote {expected!r}, read back {actual!r}"

    print(f"OK: wrote {ENTRY!r} ({len(expected)} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
