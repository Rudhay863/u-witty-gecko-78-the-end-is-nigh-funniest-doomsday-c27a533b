"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line to /output/entry.txt: the day the world ends
plus a short funny reason. Pi Day is the day the joke and the date
are the same idea: pi runs out, so the universe runs out of numbers.
"""

import os

LINE = (
    "March 14, 2032: mathematicians find the last digit of pi, "
    "and the universe, fresh out of numbers, rounds humanity down to zero."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
