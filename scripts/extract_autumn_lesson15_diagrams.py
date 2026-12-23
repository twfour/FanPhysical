#!/usr/bin/env python3
"""Crop the printed diagrams for Autumn lesson 15 from rendered PDF pages."""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = Path("/tmp/autumn15-pdf-pages-TGXMP8")
OUT = ROOT / "assets/problem-images/autumn-lesson15"

# name: page, x, y, width, height in the 2976 x 4210 rendered page.
CROPS = {
    "course-02": (1, 1450, 900, 1150, 430),
    "course-03": (1, 520, 1780, 2050, 720),
    "course-04": (1, 430, 2500, 2200, 1420),
    "course-05": (2, 1050, 120, 1550, 680),
    "homework-01": (2, 1580, 2040, 1200, 720),
    "homework-02": (2, 1450, 2920, 1300, 760),
    "homework-03": (3, 1450, 0, 1300, 700),
    "homework-04": (3, 1350, 650, 1500, 880),
    "homework-05": (3, 1450, 1500, 1350, 880),
    "homework-06": (3, 1450, 2380, 1350, 760),
    "homework-07": (3, 1400, 3220, 1400, 900),
    "homework-08": (4, 1450, 40, 1350, 650),
    "homework-09": (4, 1400, 620, 1400, 720),
    "homework-10": (4, 1950, 1260, 800, 1050),
    "homework-11": (4, 2050, 2200, 720, 970),
    "homework-12": (4, 1450, 3280, 1400, 830),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (page, x, y, width, height) in CROPS.items():
        source = PAGES / f"page-{page}.png"
        target = OUT / f"{name}.webp"
        cropped = OUT / f".{name}.png"
        subprocess.run(
            ["sips", "-c", str(height), str(width), "--cropOffset", str(y), str(x),
             str(source), "--out", str(cropped)],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        subprocess.run(["cwebp", "-quiet", "-q", "88", str(cropped), "-o", str(target)], check=True)
        cropped.unlink()
    print(f"wrote {len(CROPS)} diagram crops to {OUT}")


if __name__ == "__main__":
    main()
