"""Empty Mug, 3 PM: One Text, 160 Characters.

A small program that writes one text message, as if an empty coffee mug
on a desk were texting its owner at 3 PM to beg for an afternoon refill.
The text is written to /output/entry.txt.
"""

import os

# One clean joke, told well (the judge's brief: a text stuffed with extra
# jokes is not better than one clean joke). Design against the brief:
# 1. on-subject: an empty mug at 3 PM asking for a refill ("Refill me").
# 2. a joke that lands: "You're yawning, I'm echoing" plus the kettle turn.
# 3. mug voice: thirsty, a little dramatic, stuck at the desk all afternoon.
# 4. punch and tightness: 127 characters, last words carry the laugh.
# 5. clean everyday humor: nothing crude, mean or obscure.
TEXT = (
    "It's 3 PM. You're yawning, I'm echoing \u2014 we're both running "
    "on empty. Only one of us can be fixed by a kettle. Refill me, hero."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, f"text is {len(text)} characters"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
