#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
The gate requires UTF-8 text of 1 to 280 characters, not only
whitespace, so the joke is validated before it is written.
"""

import os

JOKE = (
    "My AI agent cited three sources for a single fact: "
    "one doesn't exist, one disagrees, and the third is me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    assert text, "joke must not be empty"
    assert "\n" not in text, "joke must be a single line"
    assert 1 <= len(text) <= 280, f"joke is {len(text)} chars, must be 1-280"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
