"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (at most 25 words, 1-200 characters) to
/output/entry.txt, falling back to ./output/entry.txt locally.
"""

import os

ENTRY = (
    "Grandma, I'm an influencer: companies pay me to hold their soup "
    "on camera, smile, and swear—sorry, Grandma—it's better than yours."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    print(f"{ENTRY} ({len(ENTRY.split())} words, {len(ENTRY)} chars) -> {path}")


if __name__ == "__main__":
    main()
