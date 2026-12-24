"""What Your Empty Mug Texts You at 3 PM.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = "it's 3 p.m. and i'm still empty. you've refilled your water bottle twice. twice. come get me before i start texting the kettle."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Jealousy over the twice-refilled water bottle, with the kettle threat saved for last.
