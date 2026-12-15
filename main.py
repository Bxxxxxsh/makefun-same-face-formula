#!/usr/bin/env python3
"""Write a reusable same-face AI image formula to /output/entry.txt.

The formula locks one character's face, the style and the light in
blocks that are pasted verbatim; only the scene slot ever changes.
"""

import os

FORMULA = """FACE LOCK (paste verbatim, never edit): "Mara Voss, 34, harbour cartographer; oval face 1.4x tall as wide, eyes one eye-width apart, chipped left incisor, mole below right ear, black bob, silver streak at left temple, amber eyes."
STYLE + LIGHT LOCK: "flat gouache editorial illustration, ink outlines, palette teal/ochre/cream only; window light from camera-left, shadow falling right, no rim light."
TEMPLATE: [FACE LOCK] + [STYLE + LIGHT LOCK] + "[SCENE], [ACTION], [PROP], waist-up, eye-level, 4:5, seed 4217."
SAME MARA, THREE SCENES: 1) charting a storm map by lamplight, dividers in hand; 2) arguing with a ferry captain on a wet pier, chart under one arm; 3) asleep over the finished map, silver streak across the coastline. Incisor, mole and streak never move.
CHECKLIST: ratios, mole, streak on correct sides? Palette still three colours? Light left, shadow right? Any drift: regenerate the scene slot only - never rewrite a lock to match a bad render."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
