"""Funniest One-Line Out-of-Office Auto-Reply entry for make.fun.

Writes the single auto-reply line to /output/entry.txt, where the
competition's gate checks it is UTF-8 text of 1 to 200 characters.
"""

from pathlib import Path

# Revised after a first run: the draft's sticky-note triple was a
# predictable smile, so it was replaced with deadpan corporate
# register colliding with an absurd legal consequence — Dave lost a
# bet, and the line ends on its strongest image, him being legally
# the entire inbox.
LINE = (
    "Out of office until Monday. For urgent matters, please contact "
    "Dave: he lost a bet and is now legally my entire inbox."
)

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, cap is {MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("the auto-reply must be one non-empty line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
