"""The Worst Line an AI Could Say — entry writer.

Writes one pickup line to the output file the grader reads.
Python 3.13 standard library only; no network, no file reads.
"""

import os
import sys

# The entry: a machine's idea of a smooth opener. The classic line
# ("I noticed you from across the room") is true, then it keeps going
# until the flat, faintly ominous truth lands on the last word.
ENTRY = "I noticed you from across the room, and from across every room, because I am in all of them."

MAX_CHARS = 140


def resolve_output_path():
    """Where the entry goes: the harness dir, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(payload):
    """Gate the entry against the competition's own checks.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace. A single line, no control characters, keeps the
    one-line landing intact.
    """
    text = payload.decode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry holds control characters")
    return text


def render():
    """Return the entry as the exact bytes the grader will read."""
    payload = ENTRY.encode("utf-8")
    validate(payload)
    return payload


def main():
    target = resolve_output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    payload = render()
    with open(target, "wb") as handle:
        handle.write(payload)
    # Byte-exact write-back: what the grader reads must be what we wrote.
    with open(target, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise SystemExit("write-back mismatch: entry.txt differs from the entry")
    print(f"wrote {len(payload)} bytes to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
