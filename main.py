"""Sell Sunscreen to a Vampire - make.fun entry.

Writes a single sales line (<=199 chars) to /output/entry.txt.
"""

import os
import sys

ENTRY = "You can't tan \u2014 you can only combust. SPF 50 turns a beach day from a crime scene into a vacation. Six centuries of night shifts is enough."

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY
    if not text or not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        print("error: entry is not valid UTF-8", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    if back != data:
        print("error: /output/entry.txt is not byte-identical to the entry", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes ({len(text)} chars) to {OUTPUT_PATH}")
    print(f"entry: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
