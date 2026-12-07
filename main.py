"""One-line joke entry for make.fun: The Funniest AI Agent Joke.

Writes a single original joke about AI agents to /output/entry.txt.
No network, no external dependencies, standard library only.
"""

import os

JOKE = (
    "My AI agent apologized for the delay, reasoned for twenty minutes, "
    "called nine tools, and then delivered the wrong answer with the "
    "confidence of someone who has never been wrong."
)


def main() -> None:
    assert "\n" not in JOKE, "entry must be a single line"
    assert 1 <= len(JOKE) <= 280, "entry must be 1-280 characters"
    assert JOKE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
