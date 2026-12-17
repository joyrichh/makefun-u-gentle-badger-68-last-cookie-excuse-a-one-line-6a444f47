#!/usr/bin/env python3
"""Last Cookie Excuse: one line, personalized-evidence twist.

No Santa, no diet pun: the icing name makes eating the cookie a legal
duty, which is the surprise turn, and the punchline lands dead last.
"""
import os
from pathlib import Path

GATE_MAX_CHARS = 120
LINE = (
    "The last cookie had my name in icing, and legally I cannot "
    "leave personalized evidence unattended."
)

def build_entry_text() -> str:
    return LINE + "\n"

def check_gate(payload: str) -> None:
    assert payload.isascii()
    assert len(payload.strip().splitlines()) == 1
    assert "cookie" in payload and "icing" in payload
    assert 1 <= len(payload) <= GATE_MAX_CHARS, len(payload)

def deliver() -> Path:
    payload = build_entry_text()
    check_gate(payload)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target

if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
