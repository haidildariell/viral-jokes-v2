"""Viral AI One-Line Jokes v2 — writes one original joke to /output/entry.txt.

Joke: AI taxidermist restores a rare Solenodon specimen with obsessive
precision, then admits it guessed the snout. Setup, twist, concrete image.
Deterministic: same single line on every run. Stdlib only, no I/O besides
the one output file.
"""

import os

SETUP = "The AI taxidermist restored a Solenodon specimen with 14,000 stitches,"
TWIST = "then confessed it had guessed the snout;"
IMAGE = (
    "the finished animal now looks like a velvet purse "
    "with a surprised pipe cleaner sticking out."
)


def build_joke():
    """Assemble setup + twist + concrete closing image into one line."""
    return " ".join([SETUP, TWIST, IMAGE])


def validate(line):
    """Gate: one line, 1-280 UTF-8 chars, no stray whitespace."""
    assert line == line.strip(), "joke has stray whitespace"
    assert "\n" not in line, "joke must be a single line"
    assert 1 <= len(line) <= 280, "joke must be 1-280 chars"
    assert len(line.encode("utf-8")) <= 280, "joke must fit 280 UTF-8 bytes"
    return line


JOKE = build_joke()


def main():
    line = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
