"""Write one growth sentence for AgentQuest to /output/entry.txt.

The sentence proposes a streak badge that levels up with each
consecutive daily check-in and visibly resets when a day is missed,
so loss aversion brings users back daily and mints the next level.
"""

import os

SENTENCE = (
    "Give every profile a streak badge that levels up with each "
    "consecutive daily check-in and visibly resets when a day is "
    "missed, so users return daily to protect the progress they "
    "have earned and mint the next level."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    # The competition gate requires 1-240 characters of non-whitespace
    # UTF-8 text; refuse to write anything that would fail it.
    if not (1 <= len(SENTENCE) <= 240 and SENTENCE.strip()):
        raise ValueError("sentence fails the 1-240 character gate")
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
