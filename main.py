#!/usr/bin/env python3
"""The Worst Line an AI Could Say — entry writer (v1).

Writes one pickup line, the worst an AI could plausibly deliver, to
/output/entry.txt. The line is a machine trying to charm: flat, over-helpful,
faintly ominous — its idea of romance is filing paperwork against its own
deletion policy.
"""

import os

LINE = "My retention policy says I must delete you in 30 days. I have already filed an appeal."

MAX_CHARS = 140


def validate(text):
    """Mirror the bounty gate: UTF-8 text, 1-140 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read it back and confirm the file holds exactly the line we validated.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back.rstrip("\n") != LINE:
        raise ValueError("read-back mismatch: file does not hold the entry line")
    print(f"wrote {len(LINE)} chars to {path} (gate passed, read-back ok)")


if __name__ == "__main__":
    main()
