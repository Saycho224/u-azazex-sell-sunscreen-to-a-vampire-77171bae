#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry writer.

Writes the single-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), validating it against the competition
gate first: UTF-8 text, 1-199 characters, not only whitespace,
exactly one line, no control characters, no trailing newline.

Python 3 standard library only. No network access.
"""

import hashlib
import os
import sys

ENTRY = "One dab buys the vampire a sunrise, a beach day, and a tan he will never see \u2014 the sun pays rent now."

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Check the entry against the gate. Raise ValueError on failure."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry length %d chars outside gate %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        if ord(ch) < 0x20 and ch not in ("\t",):
            raise ValueError("entry contains control character U+%04X" % ord(ch))
        if ord(ch) == 0x7F:
            raise ValueError("entry contains DEL control character")
    # Must round-trip as UTF-8.
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    payload = entry.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = out_dir if out_dir.endswith("entry.txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

    with open(out_path, "wb") as fh:
        fh.write(payload)

    # Verify the written file byte-for-byte.
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != payload:
        sys.stderr.write("ERROR: written entry.txt does not match expected bytes\n")
        return 1
    digest = hashlib.sha256(written).hexdigest()
    sys.stdout.write(
        "wrote %s (%d bytes, %d chars, sha256 %s)\n"
        % (out_path, len(written), len(entry), digest)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
