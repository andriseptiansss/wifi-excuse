#!/usr/bin/env python3
"""Funniest one-line excuse your Wi-Fi gave for dropping."""
import os
from pathlib import Path

TEXT = (
    "'i didn't drop you, i just needed a minute' my wifi said at 9:04pm, "
    "right as my ranked match disconnected and my team typed ??? in chat."
)
MAX_CHARS = 200


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
