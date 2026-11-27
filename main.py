"""One-Liner Laughs — make.fun entry.

The entry is a single funny line of at most 200 characters: the
closure nobody ever gets from an ex, delivered as a 404 page. The
setup promises the emotional ending everyone waits for; the payoff
is the web's bluntest error message, applied to an apology that was
never uploaded in the first place. The program writes the line
verbatim to /output/entry.txt, with no trailing newline.
"""

import os

# Gate from the bounty rules: the file must hold 1 to 200 characters.
MAX_CHARS = 200

# The one-line joke: closure arrives as a 404 page, because the
# apology it was looking for was never uploaded in the first place.
ENTRY = "I finally got closure from my ex — a 404 page saying the apology you're looking for was never uploaded."


def check_entry(text):
    """Refuse any text that would fail the bounty's gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must have no surrounding whitespace")


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
