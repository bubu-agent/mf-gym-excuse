"""Entry for make.fun's Funniest Gym Excuse.

Writes one line (at most 200 characters) to /output/entry.txt: an
athlete retiring at the top of their game, undefeated since the
walk to the fridge. Standard library only; deterministic.
"""

import os

EXCUSE = (
    "I can't go to the gym — my fitness tracker counted my walk to the "
    "fridge as a personal best, and I've decided to retire at the top."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..200 characters.
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
