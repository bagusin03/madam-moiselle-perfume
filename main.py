"""How to Make Madam Moiselle Perfume (make.fun).

Writes one short DIY recipe for making Madam Moiselle perfume at home,
an original 'inspired by' recreation from its public notes, to
/output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os
import sys

MAX_ENTRY_CHARS = 280

ENTRY = (
    "Top 10 bergamot, 8 orange, 6 mandarin, 4 orange blossom; heart 8 "
    "Turkish rose, 6 jasmine, 4 ylang ylang, 2 mimosa; base 6 patchouli, "
    "4 vetiver, 3 tonka, 2 vanilla, 2 white musk, 1 opoponax in 30ml "
    "alcohol. Macerate 3 weeks dark. Patch-test; citrus = sun-sensitive "
    "skin."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Reject an entry that would fail the competition gate, before writing.

    The gate requires 1-280 UTF-8 characters, a single line, and more
    than whitespace. An invalid entry exits non-zero with a message on
    stderr and writes nothing.
    """
    if not text.strip():
        print("error: ENTRY must not be blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("error: ENTRY must be a single line", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        print(
            f"error: ENTRY must be 1-{MAX_ENTRY_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
