"""The Printer Excuse Open — make.fun entry.

Deterministic program: writes one excuse line for a printer that failed
at the worst possible moment to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only. No network, no randomness, no stdout output.
"""

import os

ENTRY = "I printed your boarding pass to Paris, then booked myself a window seat instead."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Hard guard: exactly one sentence, one terminal period, 1-160 chars.
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must have no leading or trailing whitespace")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in one period")
    if not (1 <= len(ENTRY) <= 160):
        raise ValueError("entry must be 1-160 characters")
    if not (11 <= len(ENTRY.split()) <= 18):
        raise ValueError("entry must be 11-18 words (one-breath line)")
    if ";" in ENTRY or "\u2014" in ENTRY or "\n" in ENTRY:
        raise ValueError("entry must contain no semicolon, em-dash, or newline")
    if not all(32 <= ord(ch) <= 126 for ch in ENTRY):
        raise ValueError("entry must be printable ASCII only")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Byte-level read-back verification: the file must be exactly ENTRY.
    with open(path, "rb") as f:
        if f.read() != ENTRY.encode("utf-8"):
            raise ValueError("read-back mismatch")


if __name__ == "__main__":
    main()
