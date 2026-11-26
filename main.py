"""One-star review of the Moon.

Writes a single short review to /output/entry.txt for make.fun's
"The Moon Gets One Star" bounty. Standard library only.
"""

import os

REVIEW = (
    "One star. Turns my neighbors into wolves once a month "
    "and still gets called romantic."
)
# The grievance only works for the Moon: only the full moon is blamed
# for turning people into wolves, and only the Moon gets called
# romantic for it. Rating up front, grievance, then the kicker.

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW.strip()
    if not text:
        raise SystemExit("review is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("review must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"review is {len(text)} chars, over the {MAX_CHARS} limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
