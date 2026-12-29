#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os
import tempfile

ENTRY = (
    "Sorry, we panicked when you jingled us at the lock like a tambourine, "
    "so we hid behind the takeaway menus until the locksmith's van "
    "turned the corner."
)


def validate(entry: str) -> None:
    # Non-empty, no edge whitespace, 1-200 chars, single line.
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise
    os.chmod(path, 0o644)
    # Read back and verify the written entry matches exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match ENTRY")
    validate(written)


if __name__ == "__main__":
    main()
