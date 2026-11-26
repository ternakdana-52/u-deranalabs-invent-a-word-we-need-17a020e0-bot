#!/usr/bin/env python3
"""Invent a Word We Need — writes one coined word + definition to /output/entry.txt.

Entry: "doomnesia (n.) — opening your phone to do one thing and forgetting
what it was before the screen lights up." (110 characters, one line, UTF-8.)
"""

import os
import sys

ENTRY = "doomnesia (n.) — opening your phone to do one thing and forgetting what it was before the screen lights up."
MAX_CHARS = 140


def main():
    line = ENTRY
    if not (1 <= len(line) <= MAX_CHARS):
        print(f"invalid length: {len(line)} chars (must be 1-{MAX_CHARS})", file=sys.stderr)
        return 1
    if not line.strip():
        print("invalid: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("invalid: entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in line) or "\t" in line:
        print("invalid: entry contains a control character", file=sys.stderr)
        return 1
    line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    # Read back and verify the file holds exactly the intended line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("verification failed: file content differs from entry", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(line)} chars, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
