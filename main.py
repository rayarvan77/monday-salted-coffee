"""Monday morning, documented in a single breath.

Running this file drops the excuse into /output/entry.txt
exactly as written, with a guard rail on its length.
"""

import os

# Alternatives considered: mismatched shoes that had never
# met, keys hiding in yesterday's jeans, and the salted
# coffee that survived below. Drinking it anyway is the
# detail that makes the disaster feel truly Monday.
LINE = (
    "I set three alarms, slept through the whole concert, "
    "salted my coffee instead of sugaring it, and drank it "
    "anyway — Monday had already won."
)
LIMIT = 160


def main() -> None:
    """Validate the line, then leave it for the judge."""
    assert LINE.strip(), "Monday cannot be blamed for an empty file"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars busts the {LIMIT} cap"
    assert LINE.count("\n") == 0, "the disaster fits on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"entry ready: {len(LINE)}/{LIMIT} characters")


if __name__ == "__main__":
    main()
