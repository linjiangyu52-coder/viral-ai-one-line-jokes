"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke as plain text to /output/entry.txt.

Rules from the competition description:
- one joke only, one line, at most 280 characters;
- original: no copying or rewording a known joke;
- no slurs, no hate, no targeting a protected group.

The joke below was written for this entry. It sets up the familiar
"make the AI more human" request and turns it: the AI copies the most
human flaws — confident wrongness, blaming the update, and then asking
to be rated on its apology.
"""

import os

JOKE = (
    "I asked my AI to act more human, so now it confidently gives "
    "wrong answers, blames the last update, and asks me to rate its apology."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(joke: str) -> str:
    """Check the joke meets the competition's gate, and return it cleaned."""
    text = joke.strip()
    if not text:
        raise ValueError("joke must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"joke is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def output_path() -> str:
    """Where to write the entry: /output in the grading sandbox."""
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        return OUTPUT_PATH
    except PermissionError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> None:
    text = validate(JOKE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
