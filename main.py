#!/usr/bin/env python3
"""Write the single-line midnight red-build excuse to the output directory."""
import os
import sys
from pathlib import Path

MAX_CHARS = 180


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        print(f"error: source file missing: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: entry.txt must contain exactly one line (found {len(lines)})",
            file=sys.stderr,
        )
        return 1
    line = lines[0]
    if not line.strip():
        print("error: entry.txt is empty or whitespace only", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry exceeds {MAX_CHARS} characters ({len(line)})", file=sys.stderr)
        return 1
    # A stray tab or control character would still pass the length gate but
    # reads as a broken line to the judge; reject it here instead.
    if any(ord(ch) < 32 for ch in line):
        print("error: entry.txt contains a control character", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # newline="\n" keeps the output byte-identical on every platform and run.
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
