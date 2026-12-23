"""One Image Prompt That Always Works: entry program.

Writes a two-line text to /output/entry.txt. Line one is a reusable
image-generation prompt with a [subject] slot that can be pointed at
almost anything; line two names the one concrete visual detail the
prompt forces into every picture: a single burnt matchstick lying in
front of the subject, which gives each image a scale cue and a small
story. The whole file stays within the 140-character gate.
"""

import os

PROMPT = (
    "Eye-level 35mm photo of [subject] on a scratched table, left "
    "window light, plain wall, one burnt matchstick in front"
)
DETAIL = "One burnt matchstick"
TARGET = "/output/entry.txt"
BANNED = ("stunning", "beautiful", "realistic", "highly detailed",
          "8k", "masterpiece")


def build_text() -> str:
    """Assemble the entry and hold it to the competition's rules."""
    text = PROMPT + "\n" + DETAIL + "\n"
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert len(PROMPT) <= 140, "prompt line over 140 characters"
    assert len(text) <= 140, "whole entry over the 140-character gate"
    assert "[subject]" in PROMPT, "prompt needs its subject slot"
    lowered = text.lower()
    for word in BANNED:
        assert word not in lowered, f"generic quality word: {word}"
    for word in ("burnt", "matchstick"):
        assert word in PROMPT and word in DETAIL, "detail not forced"
    return text


def main() -> None:
    text = build_text()
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")
    print(f"wrote {TARGET}: {len(text)} characters, gate ok")


if __name__ == "__main__":
    main()
