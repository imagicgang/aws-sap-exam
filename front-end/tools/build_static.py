#!/usr/bin/env python3
"""Assemble the dependency-free static website into dist/."""
from pathlib import Path
import json
import os
import shutil
ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
if DIST.exists():
    shutil.rmtree(DIST)
DIST.mkdir(parents=True)
for name in ("index.html", "app.js", "auth.js", "styles.css"):
    shutil.copy2(ROOT / name, DIST / name)
(DIST / "data").mkdir()
shutil.copy2(ROOT / "data" / "questions.json", DIST / "data" / "questions.json")
auth_config = {
    "cognitoDomain": os.environ.get("COGNITO_DOMAIN", ""),
    "clientId": os.environ.get("COGNITO_CLIENT_ID", ""),
}
(DIST / "auth-config.json").write_text(json.dumps(auth_config), encoding="utf-8")
print(f"Built static website in {DIST}")
