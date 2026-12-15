"""Write one funny excuse for running late to /output/entry.txt."""

import os

# The joke: the culprit joins the search. Ending on the arsonist simile
# gives the excuse its unexpected, quotable turn in a single sentence.
LINE = (
    "Sorry I'm late; my toddler hid one of my shoes, then volunteered "
    "to help find it like a tiny arsonist joining the fire brigade."
)


def main() -> None:
    """Write the single-line entry, creating the output folder if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
