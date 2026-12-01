"""Emit the one-line excuse for the Midnight Red Build bounty.

The script looks for entry.txt next to itself, checks that the file
holds exactly one line of 1-180 characters, and copies that line
(with a trailing newline) into the output directory chosen by the
runner: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
import sys
from pathlib import Path


def load_entry(source_path):
    """Return the validated single-line entry stored at source_path."""
    if not source_path.is_file():
        raise FileNotFoundError(
            f"entry source not found: {source_path} "
            "(expected entry.txt beside main.py)"
        )
    raw_text = source_path.read_text(encoding="utf-8")
    lines = raw_text.splitlines()
    if len(lines) != 1:
        raise ValueError(
            f"entry must be exactly one line, found {len(lines)}"
        )
    line = lines[0]
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if not 1 <= len(line) <= 180:
        raise ValueError(
            f"entry length must be 1-180 characters, got {len(line)}"
        )
    return line


def pick_output_dir():
    """Return the directory the runner wants the result written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    try:
        entry_line = load_entry(source)
    except (FileNotFoundError, ValueError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    destination_dir = pick_output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.txt"
    target.write_text(entry_line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
