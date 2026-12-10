#!/usr/bin/env python3
"""make.fun entry: a one-sentence joke about office life.

The program takes a single joke — fifteen minutes of standup where
everyone claims to have no blockers — and saves it as entry.txt for
the harness to read.
"""
import os
from pathlib import Path

# The joke: everyone reports "no blockers" while the meeting itself is
# the thing blocking them — the punchline is the meeting, not the work.
JOKE = "Our daily standup is fifteen minutes of eight people saying 'no blockers' while visibly blocked by the meeting itself."


def tell_joke(text, folder):
    """Write the joke into folder/entry.txt and set its permissions."""
    # The bounty gate: one sentence, under 200 characters, nothing but the joke.
    assert 1 <= len(text) <= 199, "joke must be 1-199 characters"
    assert text.strip(), "joke must not be whitespace only"
    assert "\n" not in text, "joke must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    tell_joke(JOKE, out_folder)


if __name__ == "__main__":
    main()
