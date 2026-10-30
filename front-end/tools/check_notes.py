#!/usr/bin/env python3
"""Validate study notes in data/questions.json against the format-2 rules in CLAUDE.md.

Usage (run from front-end/, after tools/parse_exam.py):
  python3 tools/check_notes.py 133          one question
  python3 tools/check_notes.py 131-140      a range
  python3 tools/check_notes.py --all        every question (reports old-format ones as INFO)
  python3 tools/check_notes.py --progress   list which questions are already format 2
Exit code is 1 if any ERROR is found in a checked format-2 question.
"""
from __future__ import annotations

import re

import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "questions.json"
REQUIRED_TEXT = ["stemTh", "answerTh", "shortNoteTh", "overviewTh", "memoryTipTh"]
TONES = {"source", "compute", "storage"}
DOCS_PREFIX = "https://docs.aws.amazon.com/"


def check_format2(q: dict) -> tuple[list[str], list[str]]:
    errors, warns = [], []
    s = q.get("study") or {}
    letters = [o["letter"] for o in q["options"]]
    wrong = [l for l in letters if l not in q["answers"]]

    for key in REQUIRED_TEXT:
        if not str(s.get(key, "")).strip():
            errors.append(f"missing/empty {key}")
    for l in letters:
        if not str((s.get("optionsTh") or {}).get(l, "")).strip():
            errors.append(f"optionsTh missing option {l}")
    for l in wrong:
        if len(str((s.get("distractorsTh") or {}).get(l, "")).strip()) < 20:
            errors.append(f"distractorsTh missing/too short for option {l}")
    for l in (s.get("distractorsTh") or {}):
        if l in q["answers"]:
            warns.append(f"distractorsTh has an entry for correct option {l}")

    glossary = s.get("sourceGlossaryTh") or []
    if len(glossary) < 8:
        warns.append(f"sourceGlossaryTh has only {len(glossary)} entries (inventory every term in stem + ALL options)")
    for i, g in enumerate(glossary):
        if not g.get("term") or not g.get("meaning"):
            errors.append(f"sourceGlossaryTh[{i}] needs term and meaning")
    if not s.get("sourceTermsEn"):
        warns.append("sourceTermsEn is empty")

    refs = s.get("references") or []
    if not refs:
        errors.append("references is empty (add docs.aws.amazon.com links)")
    for r in refs:
        if not str(r.get("url", "")).startswith(DOCS_PREFIX):
            errors.append(f"reference not under {DOCS_PREFIX}: {r.get('url')}")
        if re.search(r"(^|[/?&=_.-])search([/?&=_.-]|$)", str(r.get("url", "")).lower()):
            errors.append(f"reference looks like a search page: {r.get('url')}")

    d = s.get("diagram")
    if d is None:
        if not s.get("overviewFlow"):
            errors.append("need `diagram` (preferred) or `overviewFlow`")
        else:
            warns.append("no layered `diagram`; only overviewFlow (fine only for simple linear flows)")
    else:
        layers = d.get("layers") or []
        if not 2 <= len(layers) <= 4:
            warns.append(f"diagram has {len(layers)} layers (expected 2-4)")
        for li, layer in enumerate(layers):
            if not layer.get("label"):
                errors.append(f"diagram.layers[{li}] missing label")
            if layer.get("tone") not in TONES:
                errors.append(f"diagram.layers[{li}].tone must be one of {sorted(TONES)}")
            groups = layer.get("groups") or []
            if not groups:
                errors.append(f"diagram.layers[{li}] has no groups")
            if len(groups) > 4:
                warns.append(f"diagram.layers[{li}] has {len(groups)} groups (max 4 recommended)")
            for gi, g in enumerate(groups):
                if g.get("status") not in ("existing", "new"):
                    errors.append(f"diagram.layers[{li}].groups[{gi}].status must be existing|new")
                nodes = g.get("nodes") or []
                if not nodes:
                    errors.append(f"diagram.layers[{li}].groups[{gi}] has no nodes")
                for ni, n in enumerate(nodes):
                    if not n.get("title"):
                        errors.append(f"diagram node [{li}.{gi}.{ni}] missing title")
                    if ni > 0 and not n.get("via"):
                        warns.append(f"diagram node [{li}.{gi}.{ni}] has no `via` (label what the arrow carries)")
        links = d.get("links") or []
        if layers and len(links) != len(layers) - 1:
            errors.append(f"diagram.links must have {len(layers) - 1} entries (layers-1), has {len(links)}")
        if not d.get("footnote"):
            warns.append("diagram.footnote missing (state that it is conceptual)")

    if s.get("format") != 2:
        errors.append('missing "format": 2')
    return errors, warns


def parse_selection(args: list[str], ids: list[int]) -> list[int]:
    if not args or args[0] == "--all":
        return ids
    out: list[int] = []
    for a in args:
        if "-" in a:
            lo, hi = a.split("-", 1)
            out += [i for i in ids if int(lo) <= i <= int(hi)]
        else:
            out.append(int(a))
    return out


def main() -> int:
    questions = json.loads(DATA.read_text(encoding="utf-8"))
    by_id = {q["id"]: q for q in questions}
    args = sys.argv[1:]
    if args and args[0] == "--progress":
        done = [q["id"] for q in questions if (q.get("study") or {}).get("format") == 2]
        print(f"format 2 done: {len(done)}/{len(questions)}")
        print(", ".join(map(str, done)) or "(none)")
        return 0
    if not args:
        print(__doc__)
        return 0
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        selected = [q["id"] for q in questions]
    else:
        selected = parse_selection(args, [q["id"] for q in questions])
    failed = False
    old = 0
    for qid in selected:
        q = by_id.get(qid)
        if not q:
            print(f"Q{qid}: ERROR not found")
            failed = True
            continue
        if (q.get("study") or {}).get("format") != 2:
            old += 1
            if len(selected) <= 20:
                print(f"Q{qid}: INFO old format (not yet redone)")
            continue
        errors, warns = check_format2(q)
        status = "OK" if not errors else "FAIL"
        print(f"Q{qid}: {status}")
        for e in errors:
            print(f"   ERROR {e}")
        for w in warns:
            print(f"   warn  {w}")
        failed = failed or bool(errors)
    if old:
        print(f"({old} of {len(selected)} selected questions are still old format)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
