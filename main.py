#!/usr/bin/env python3
"""Validate the letter and write it to /output/entry.txt."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
letter = (ROOT / "entry.txt").read_text(encoding="utf-8").strip()
assert letter, "letter must not be empty"
assert len(letter) <= 700, f"letter is {len(letter)} characters (max 700)"
assert "never buy faster than you can explain it" in letter, "the one lesson is missing"
assert "TODO" not in letter and "Lorem" not in letter, "placeholder text left in letter"

try:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(letter + "\n", encoding="utf-8")
except OSError:
    out = ROOT / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(letter + "\n", encoding="utf-8")

print(letter)
print(f"\n({len(letter)}/700 characters) -> {out}")
