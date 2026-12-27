"""Out-of-office reply for New Year's Day.

Writes exactly one sentence to /output/entry.txt.
The joke: the sender's message earns the honour of being the first
email of the new year that will be politely pretended away.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Front-load the genuine OOO facts (away, holiday, return date),
# then land the punchline at the very end where it hits hardest.
REPLY = (
    "Out of office for New Year's Day until Jan 2, so congratulations: "
    "yours is officially the first email I will pretend I never saw "
    "this year."
)


def check_sentence(text):
    """Guard the contest rules before anything touches disk."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"length {len(text)} outside 1-280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("reply must be a single line")
    # One sentence: a single terminal full stop, and no other
    # sentence-ending punctuation hiding in the middle.
    if not text.endswith("."):
        raise ValueError("reply must end with a full stop")
    body = text[:-1]
    for mark in ".!?":
        if mark in body:
            raise ValueError(f"extra sentence mark {mark!r} found")


def main():
    check_sentence(REPLY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REPLY)
    print(f"wrote {len(REPLY)} characters to {OUTPUT_PATH}")
    print(REPLY)


if __name__ == "__main__":
    main()
