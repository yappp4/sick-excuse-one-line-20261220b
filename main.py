#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one sick-day excuse line to entry.txt in the output directory."""

import os
import stat
from pathlib import Path

EXCUSE = (
    "Calling in sick: I sneezed at 8:59, my cat landed on send with "
    "47 pages of 'mmmmmmmm' for my boss, and HR wants a meeting about my tone."
)
MAX_CHARS = 160


def output_directory() -> Path:
    """Return the grader-provided output dir, falling back to ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent / "output"


def validate(text: str) -> str:
    """Enforce the gate: one non-blank UTF-8 line of 1..160 characters."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("excuse must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"excuse is {len(cleaned)} chars, limit is {MAX_CHARS}")
    cleaned.encode("utf-8")
    return cleaned


def main() -> None:
    excuse = validate(EXCUSE)
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(excuse + "\n", encoding="utf-8")
    # The collector reads outputs as another user; keep the file readable.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(excuse)


if __name__ == "__main__":
    main()
