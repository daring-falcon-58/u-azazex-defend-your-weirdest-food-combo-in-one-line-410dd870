"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt), the path the competition gate reads.

The line: a defence of gravy on ice cream — hot/salty vs cold/sweet,
a four-way contrast that ends in a hug. Chosen from 36 candidates
scored 0-5 per judge criterion (see candidates.md); this line was the
unique top scorer at 25/25.
"""

import hashlib
import os
import sys

LINE = "Gravy on ice cream: hot, salty, cold, sweet \u2014 a four-way argument that ends in a hug."

# Pinned after first verification (see builder log): the sha256 of the
# exact bytes written. A write-back mismatch raises instead of passing.
EXPECTED_SHA256 = "6cddc663b09311f9c833803b9a2f8bb380b5988e3cef1d9c71ece1e2d6702cfb"


def _gate(text):
    """The competition gate, checked locally before writing."""
    if not 1 <= len(text) <= 199:
        raise ValueError("gate: entry must be 1-199 characters, got %d" % len(text))
    if text != text.strip() or not text.strip():
        raise ValueError("gate: entry must not be only whitespace or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("gate: entry must be a single line")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in text):
        raise ValueError("gate: entry holds a control character")
    text.encode("utf-8")  # gate: UTF-8 text


def main():
    _gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Write-back check: what landed must be byte-identical to the line.
    with open(path, "rb") as f:
        landed = f.read()
    if landed != data:
        raise ValueError("write-back: entry.txt does not match the line")
    digest = hashlib.sha256(landed).hexdigest()
    if EXPECTED_SHA256 != "PLACEHOLDER" and digest != EXPECTED_SHA256:
        raise ValueError("write-back: sha256 mismatch: %s" % digest)
    print("wrote %s (%d chars, sha256 %s)" % (path, len(LINE), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
