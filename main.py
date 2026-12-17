"""Write a short original DIY perfume recipe inspired by Libre to /output/entry.txt.

Deterministic: the recipe is a fixed constant, validated before writing.
"""

import os
import re

__all__ = ["TEXT", "NOTES", "validate", "main"]

TEXT = """Kitchen Perfumery: Inspired-by Libre (original blend, not the proprietary formula)
One small 30g bottle. Use fragrance oils; weigh each on a kitchen scale.
Top: lavender 1.2g, mandarin 0.6g, petitgrain 0.5g, blackcurrant 0.4g
Heart: orange blossom 1.0g, jasmine 0.8g
Base: musk 0.8g, vanilla 0.7g, cedar 0.6g, ambergris 0.4g
Carrier: perfumer's alcohol 23.0g
1. Put the alcohol in a clean glass bottle.
2. Add base, then heart, then top; cap and shake 1 minute.
3. Macerate in a dark cupboard 1-2 weeks, shaking once daily.
4. Rest 2 days, then spray lightly.
Patch test: dab a little on your inner elbow, wait 24 hours, and stop using it if irritation appears."""

NOTES = [
    "lavender",
    "mandarin",
    "blackcurrant",
    "petitgrain",
    "orange blossom",
    "jasmine",
    "musk",
    "vanilla",
    "cedar",
    "ambergris",
]


def validate(text: str) -> str:
    """Enforce the gate: 1-800 chars, all ten notes with gram amounts,
    an explicit patch-test note, and no tab characters."""
    assert 1 <= len(text) <= 800, f"length {len(text)} outside 1-800"
    assert "\t" not in text, "tab character not allowed"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
        # Each named note must carry a weighed amount, e.g. "lavender 1.2g".
        assert re.search(rf"{re.escape(note)}\s+\d+(?:\.\d+)?g\b", lowered), (
            f"missing gram amount for note: {note}"
        )
    assert "patch test" in lowered, "missing patch-test note"
    return text


def main():
    text = validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
