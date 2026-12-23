#!/usr/bin/env python3
"""Entry generator for the make.fun competition
'What Your Empty Mug Texts You at 3 PM'.

Writes a single deterministic UTF-8 line (1-160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the env
var is unset. Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "hey, it's your mug on your desk, typing with my handle. "
    "empty since 10, checked twice, and it's 3pm — "
    "refill me before I'm demoted to pen holder."
)


def validate(entry=ENTRY):
    """Return `entry` if it satisfies the competition gate, else raise."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in entry or "\t" in entry:
        raise ValueError("entry must not contain double spaces or tabs")
    if not entry.isprintable():
        raise ValueError("entry must contain only printable characters")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    lowered = entry.lower()
    for marker in ("mug", "empty", "3pm", "refill"):
        if marker not in lowered:
            raise ValueError(f"entry must mention {marker!r}")
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1-160 characters")
    encoded = entry.encode("utf-8")  # raises if not valid UTF-8 encodable
    if encoded.decode("utf-8") != entry:
        raise ValueError("entry must round-trip through UTF-8")
    if encoded.startswith(b"\xef\xbb\xbf"):
        raise ValueError("entry must not start with a UTF-8 BOM")
    return entry


def main():
    text = validate()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
