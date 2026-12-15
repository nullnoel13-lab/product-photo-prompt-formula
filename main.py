"""Product Photo Prompt Formula entry for make.fun.

Writes the formula plus one filled example (under 120 words) to
/output/entry.txt.
"""

import os

TEXT = (
    "FORMULA: Studio product photo of [product + material/color], "
    "[angle: 45-degree hero / top-down flat lay], shot on [85mm lens], "
    "on [seamless background color] with [surface], lit by [large softbox "
    "camera-left / window light], [soft shadow falling right], one prop: "
    "[prop or none], palette [2 colors], ultra-sharp, centered, [4:5 crop], "
    "negative: no hands, no text, no clutter, no reflections. "
    "EXAMPLE: Studio product photo of a matte black earbuds case, "
    "45-degree hero, 85mm lens, seamless warm-grey background, brushed "
    "stone surface, large softbox camera-left, soft shadow falling right, "
    "one prop: single green leaf, palette black and sage, ultra-sharp, "
    "centered, 4:5 crop, negative: no hands, no text, no clutter."
)


def main() -> None:
    if len(TEXT.split()) >= 120:
        raise ValueError(f"formula too long: {len(TEXT.split())} words")
    target = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
