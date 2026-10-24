#!/usr/bin/env python3
"""Assemble the dependency-free static website into dist/."""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

if DIST.exists():
    shutil.rmtree(DIST)
DIST.mkdir(parents=True)
for name in ("index.html", "app.js", "styles.css"):
    shutil.copy2(ROOT / name, DIST / name)
(DIST / "data").mkdir()
shutil.copy2(ROOT / "data" / "questions.json", DIST / "data" / "questions.json")
print(f"Built static website in {DIST}")
