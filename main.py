"""Print one funny, boss-safe excuse for completely forgetting a meeting."""

import os

EXCUSE = (
    "Sorry, I saw the reminder, nodded back at it like a coworker, "
    "and walked away feeling fully briefed."
)


def main() -> None:
    # Hard constraints: a single line, a single sentence, at most 20 words.
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert EXCUSE[-1] in ".!?", "excuse must end with sentence punctuation"
    assert sum(EXCUSE.count(mark) for mark in ".!?") == 1, (
        "excuse must be a single sentence"
    )
    assert len(EXCUSE.split()) <= 20, "excuse must be at most 20 words"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
