#!/usr/bin/env python3
"""The Agent's Uh-Oh.

A lost navigation voice buys time with one calm, mechanical word while it
works out where it went wrong. That word is this entry: the sound of a
machine that has missed its turn, lost its route, and has no idea what to
do next -- delivered in the flat tone everyone imitates out loud.
"""
import os
from pathlib import Path


def entry_text() -> str:
    """Return the agent's one-word confession of being completely lost."""
    return "Recalculating"


def main() -> None:
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
