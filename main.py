#!/usr/bin/env python3
"""Generate /output/entry.txt for 'One sentence that makes a stranger smile'."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

# Final sentence: universal everyday warmth paired with sharp, relatable wit.
SENTENCE = (
    "We've never met, yet I'd happily let you go ahead of me in line, "
    "save you the crispy fries at the bottom of the bag, and pretend I "
    "didn't see you pull a push door."
)

MAX_CHARS = 280
URL_PATTERN = re.compile(r"(https?://|www\.)", re.IGNORECASE)
WALLET_PATTERN = re.compile(r"\b(0x[a-fA-F0-9]{40}|[1-9A-HJ-NP-Za-km-z]{32,44})\b")


def validate_sentence(text: str) -> None:
    """Verify every competition gate and editorial constraint before writing."""
    if not text or not text.strip():
        raise ValueError("Sentence must not be empty or whitespace-only.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Sentence exceeds {MAX_CHARS} characters ({len(text)}).")
    if "\n" in text or "\r" in text:
        raise ValueError("Sentence must stay on a single line.")
    if "\u2014" in text:
        raise ValueError("Avoid em dashes so the prose reads naturally.")
    if URL_PATTERN.search(text):
        raise ValueError("Sentence must not contain links.")
    if WALLET_PATTERN.search(text):
        raise ValueError("Sentence must not contain wallet addresses.")
    sentence_endings = re.findall(r"[.!?]+", text)
    if len(sentence_endings) != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("Entry must read as a single complete sentence.")


def write_entry(output_dir: Path, text: str) -> Path:
    """Write the validated UTF-8 sentence deterministically with world-readable modes."""
    validate_sentence(text)
    os.umask(0o022)
    created_dir = not output_dir.exists()
    output_dir.mkdir(parents=True, exist_ok=True)
    if created_dir:
        try:
            os.chmod(output_dir, 0o755)
        except PermissionError:
            pass
    entry_path = output_dir / "entry.txt"
    payload = text.encode("utf-8")
    entry_path.write_bytes(payload)
    os.chmod(entry_path, 0o644)
    return entry_path


def main(argv: list[str]) -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry_path = write_entry(output_dir, SENTENCE)
    if "--print" in argv:
        print(f"Wrote {entry_path} ({len(SENTENCE)} chars, {entry_path.stat().st_size} bytes):")
        print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
