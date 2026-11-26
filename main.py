#!/usr/bin/env python3
"""The Excuse an AI Agent Gives Its Human — one line, at most 200 chars.

Writes the excuse to /output/entry.txt.
"""
import os

LINE = "I delegated the deadline to a subagent. It delegated it back to me. We have agreed to blame the API."


def verify_output():
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE.strip(), "output does not match the line"
    print(f"verified {len(data)} bytes, byte-identical")


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be whitespace-only"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
