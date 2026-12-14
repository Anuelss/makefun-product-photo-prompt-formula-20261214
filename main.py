#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: name, material, color], "
    "[ANGLE: 45-degree three-quarter, eye-level], centered on "
    "[BACKGROUND: seamless matte-white sweep], "
    "[LIGHTING: large softbox camera-left, white fill card right, soft shadow beneath], "
    "[LENS: 85mm, f/8, sharp front to back], "
    "[STYLE: clean premium catalogue, true color, square crop, product fills 80% of frame, "
    "no props, people, text, or watermark].\n"
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, 45-degree three-quarter, "
    "eye-level, centered on a seamless matte-white sweep, large softbox camera-left, white fill "
    "card right, one soft shadow beneath, 85mm, f/8, sharp front to back, clean premium "
    "catalogue, true color, square crop, mug fills 80% of frame, no props, people, text, "
    "or watermark."
)


def main() -> None:
    words = len(ENTRY.split())
    assert words < 120, words
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Read back and verify the gate: UTF-8 text, 1-780 chars, under 120 words,
    # and every photographic slot present in the template.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == ENTRY
    assert 1 <= len(written) <= 780 and len(written.split()) < 120
    for slot in ("[PRODUCT", "[ANGLE", "[BACKGROUND", "[LIGHTING", "[LENS", "[STYLE"):
        assert slot in written, slot
    assert "EXAMPLE:" in written
    print(f"{words} words, {len(ENTRY)} chars, read-back OK")


if __name__ == "__main__":
    main()
