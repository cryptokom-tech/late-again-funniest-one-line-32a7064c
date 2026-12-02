"""Late Again: Funniest One-Line Excuse — entry program.

The excuse is delivered deadpan, the way it would be said to a boss:
a toddler hid one shoe in the rice cooker, and the shoe only turned
up when breakfast started smelling like footwear. The premise is
domestic and specific, the lateness is explained on the first read,
and the laugh sits in the last three words.
"""

import os

# The winning line from CANDIDATES.md (C1), kept byte for byte. It
# stays one line, reads as a real excuse said to a boss, and lands
# its laugh in the words themselves, with nothing bolted on after.
EXCUSE = (
    "Sorry I'm late: my toddler hid one shoe in the rice cooker, "
    "and I found it when breakfast started smelling like footwear."
)


def check(excuse: str) -> str:
    """The gate wants 1 to 159 characters of real text, one line."""
    text = excuse.strip()
    if not 1 <= len(text) <= 159:
        raise ValueError("excuse must be 1 to 159 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("excuse must stay one line")
    return text


def main() -> None:
    text = check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d characters to /output/entry.txt" % len(text))


if __name__ == "__main__":
    main()
