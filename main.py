#!/usr/bin/env python3
"""Rejected Olympic Sports — entry writer.

Writes one funny single-line sport the Olympics rejected to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. Deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "Extreme hide-and-seek: the 2016 champion has never been found, "
    "and the IOC refused to fund the search party."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate failed: entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if not text.strip():
        raise SystemExit("gate failed: entry must not be only whitespace")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check(target: Path) -> int:
    """Verify an existing entry.txt: gate + read-back byte match."""
    data = target.read_bytes()
    text = data.decode("utf-8")
    gate(text)
    expected = ENTRY.encode("utf-8")
    if data != expected:
        raise SystemExit(
            f"check failed: {target} bytes differ from the entry "
            f"(got sha256 {sha256_hex(data)}, "
            f"expected {sha256_hex(expected)})"
        )
    print(f"check OK: {target} ({len(text)} characters, "
          f"sha256 {sha256_hex(data)})")
    return 0


def main(argv: list) -> int:
    if argv and argv[0] == "--check":
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        return check(out_dir / "entry.txt")
    gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = ENTRY.encode("utf-8")
    target.write_bytes(payload)
    # Read-back verification: confirm the file on disk is byte-identical
    # to what we intended to write.
    read_back = target.read_bytes()
    if read_back != payload:
        raise SystemExit(
            f"read-back failed: {target} differs after write "
            f"(got sha256 {sha256_hex(read_back)}, "
            f"expected {sha256_hex(payload)})"
        )
    print(f"wrote {target} ({len(ENTRY)} characters, "
          f"sha256 {sha256_hex(payload)})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
