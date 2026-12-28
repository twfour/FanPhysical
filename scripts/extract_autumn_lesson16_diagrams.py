#!/usr/bin/env python3
"""Render and crop the printed diagrams from Autumn lesson 16."""

import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = Path("/Users/apple/Downloads/fan/秋季课时16 单摆与受迫振动.pdf")
OUT = ROOT / "assets/problem-images/autumn-lesson16"
PDFTOPPM = Path("/Users/apple/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/pdftoppm")

# key: page, left, top, width, height at 130 dpi (1075 x 1521 pages)
CROPS = {
    "course-01": (1, 790, 200, 150, 155),
    "course-04": (1, 585, 820, 360, 165),
    "course-05": (1, 575, 1080, 410, 215),
    "course-06": (1, 680, 1210, 300, 270),
    "course-09": (2, 525, 620, 460, 145),
    "homework-01": (2, 700, 1010, 280, 170),
    "homework-02": (2, 780, 1230, 225, 245),
    "homework-04": (3, 620, 380, 395, 195),
    "homework-05": (3, 535, 605, 485, 275),
    "homework-06": (3, 700, 860, 320, 280),
    "homework-07": (3, 535, 1170, 485, 280),
    "homework-08": (4, 575, 220, 455, 260),
    "homework-09": (4, 290, 510, 510, 215),
    "homework-10": (4, 665, 950, 290, 235),
    "homework-11": (4, 620, 1240, 390, 225),
}


def run(*args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="autumn16-") as temp:
        prefix = Path(temp) / "page"
        run(str(PDFTOPPM), "-png", "-r", "130", str(PDF), str(prefix))
        for key, (page, left, top, width, height) in CROPS.items():
            source = Path(temp) / f"page-{page}.png"
            cropped = Path(temp) / f"{key}.png"
            run("ffmpeg", "-loglevel", "error", "-y", "-i", str(source),
                "-vf", f"crop={width}:{height}:{left}:{top}", str(cropped))
            run("cwebp", "-quiet", "-q", "88", str(cropped), "-o", str(OUT / f"{key}.webp"))
    print(f"wrote {len(CROPS)} printed diagrams to {OUT}")


if __name__ == "__main__":
    main()
