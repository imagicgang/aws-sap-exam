#!/usr/bin/env python3
"""Wrap English terms in **...** inside the four Thai review sections of format-2 notes.

Fields processed: optionsTh (values), answerTh, distractorsTh (values), shortNoteTh.
Idempotent: existing ** markers are removed first, then English runs are re-wrapped.
Usage (from front-end/):
  python3 tools/bold_english.py 128-130 133     # apply to these questions (only format 2 notes)
  python3 tools/bold_english.py --check          # report notes that have no bold yet
The site's fmt() turns **text** into <strong>text</strong>.
"""
from __future__ import annotations

import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "data"
# A token must contain at least one letter; it may contain - _ / : ' and internal dots (e.g. s3:GetObject, 10.10.0.0/16 is not matched).
TOKEN = r"[A-Za-z][A-Za-z0-9_\-/:'’]*(?:\.[A-Za-z0-9_\-/:]+)*"
RUN = re.compile(TOKEN + r"(?:[ \t]+" + TOKEN + r")*")
FIELDS = ("answerTh", "shortNoteTh")
DICT_FIELDS = ("optionsTh", "distractorsTh")


def wrap(text: str) -> str:
    text = text.replace("**", "")
    return RUN.sub(lambda m: f"**{m.group(0)}**", text)


def process_note(note: dict) -> bool:
    changed = False
    for key in FIELDS:
        if isinstance(note.get(key), str):
            new = wrap(note[key])
            changed |= new != note[key]
            note[key] = new
    for key in DICT_FIELDS:
        for k, v in list((note.get(key) or {}).items()):
            new = wrap(v)
            changed |= new != v
            note[key][k] = new
    return changed


def main() -> int:
    args = sys.argv[1:]
    files = sorted(glob.glob(str(ROOT / "study-notes-[0-9]*.json")))
    if args == ["--check"]:
        missing = []
        for f in files:
            for qid, note in json.loads(Path(f).read_text(encoding="utf-8")).items():
                if note.get("format") == 2 and "**" not in json.dumps(note.get("answerTh", ""), ensure_ascii=False):
                    missing.append(qid)
        print("format-2 notes without bold English:", ", ".join(missing) or "(none)")
        return 0
    wanted: set[str] = set()
    for a in args:
        if "-" in a:
            lo, hi = map(int, a.split("-", 1))
            wanted |= {str(i) for i in range(lo, hi + 1)}
        else:
            wanted.add(a)
    touched = []
    for f in files:
        path = Path(f)
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
        file_changed = False
        for qid in list(data):
            if qid in wanted and data[qid].get("format") == 2:
                file_changed |= process_note(data[qid])
                touched.append(qid)
        if file_changed:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    print("processed:", ", ".join(sorted(touched, key=int)) or "(none)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
