"""The Easiest Bounty in the World — entry program.

Writes exactly one word to /output/entry.txt.
"""

import os

ENTRY = "defenestration"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Exactly one word: no spaces, no punctuation, letters only.
    if len(text.split()) != 1 or not text.isalpha():
        raise ValueError("entry must be exactly one word")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
