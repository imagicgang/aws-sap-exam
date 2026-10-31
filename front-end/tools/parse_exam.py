#!/usr/bin/env python3
"""Convert the checked-in Examice transcription into static app data."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parent
SOURCE = PROJECT / "exam-banks.md"
OUT = ROOT / "data" / "questions.json"
NOTES = ROOT / "data" / "study-notes.json"
# User-corrected answer keys; retain the original PDF transcription in exam-banks.md.
ANSWER_OVERRIDES = {135: ["C"], 361: ["B"], 414: ["C"], 479: ["A"], 526: ["B"]}


def clean(text: str) -> str:
    text = text.replace("\u200b", "")
    lines = [re.sub(r"[ \t]+$", "", line) for line in text.strip().splitlines()]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def parse_block(number: int, block: str) -> dict:
    answer_match = re.search(r"\*\*Suggested answer:\s*([^*]+)\*\*", block)
    if not answer_match:
        raise ValueError(f"Q{number}: missing answer")

    preface = block[: answer_match.start()]
    candidates = list(re.finditer(r"(?m)^([A-F])\s+", preface))
    # Some question prose starts with words such as "All VPCs" or "A company".
    # Choose the candidate start followed by the longest A/B/C/... choice run;
    # ties go to the later start, which is the actual options block.
    starts = candidates
    def follows_question(start):
        before = preface[: start.start()].rstrip()
        previous_line = before.splitlines()[-1].strip() if before else ""
        return previous_line.endswith(("?", ".)", ":"))
    def run_score(start):
        next_letter = chr(ord(start.group(1)) + 1)
        cursor = start.end()
        count = 1
        for m in candidates:
            if m.start() < cursor:
                continue
            if m.start() - cursor > 1200 or m.group(1) != next_letter:
                if m.group(1) == start.group(1):
                    break
                continue
            count += 1
            cursor = m.end()
            next_letter = chr(ord(next_letter) + 1)
            if next_letter > "F":
                break
        return count
    plausible_starts = [m for m in starts if follows_question(m)]
    option_start = max(plausible_starts or starts, key=lambda m: (run_score(m), m.start())) if starts else None
    option_matches = []
    if option_start:
        expected = option_start.group(1)
        for m in candidates:
            if m.start() < option_start.start():
                continue
            if m.group(1) == expected:
                option_matches.append(m)
                expected = chr(ord(expected) + 1)
            elif m.group(1) == option_start.group(1):
                break
    if not option_matches:
        raise ValueError(f"Q{number}: no options")

    stem = clean(preface[: option_matches[0].start()])
    options = []
    for i, match in enumerate(option_matches):
        end = option_matches[i + 1].start() if i + 1 < len(option_matches) else len(preface)
        body = preface[match.end() : end]
        options.append({"letter": match.group(1), "text": clean(body)})

    answers = ANSWER_OVERRIDES.get(number, [x.strip() for x in answer_match.group(1).split(",")])
    explain_match = re.search(r"\*\*Explanation:?[ \t]*\*\*\s*([\s\S]*?)(?:\n\s*---\s*$|\Z)", block[answer_match.end() :])
    explanation = clean(explain_match.group(1)) if explain_match else ""

    if not stem or not explanation:
        raise ValueError(f"Q{number}: missing stem or explanation")
    option_letters = [o["letter"] for o in options]
    if len(option_letters) != len(set(option_letters)) or not set(answers) <= set(option_letters):
        raise ValueError(f"Q{number}: malformed choices/answer {answers} {option_letters}")

    choose = re.search(r"\(Choose\s+(two|three|\d+)\.", stem, flags=re.I)
    expected = {"two": 2, "three": 3}.get(choose.group(1).lower()) if choose else None
    if choose and choose.group(1).isdigit():
        expected = int(choose.group(1))
    return {
        "id": number,
        "stem": stem,
        "options": options,
        "answers": answers,
        "selectCount": expected or len(answers),
        "explanation": explanation,
    }


def set_label(number: int) -> str | None:
    # Practice sets appended after the main 1-529 bank: A (530-559), B (560-634), C (635-709).
    if number >= 635:
        return f"C{number - 634}"
    if number >= 560:
        return f"B{number - 559}"
    if number >= 530:
        return f"A{number - 529}"
    return None


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    study_notes = {}
    # The aggregate study-notes.json is generated output, not an input. Loading it
    # after the numbered source chunks would override recent edits with stale data.
    for notes_path in sorted(NOTES.parent.glob("study-notes-[0-9]*.json")):
        study_notes.update(json.loads(notes_path.read_text(encoding="utf-8")))
    matches = list(re.finditer(r"(?m)^### Question (\d+)\s*$", text))
    questions = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        questions.append(parse_block(int(match.group(1)), text[match.end() : end]))

    ids = [q["id"] for q in questions]
    if ids != list(range(1, 710)):
        raise ValueError(f"Expected sequential Q1-Q709, got {len(ids)} records")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    for q in questions:
        label = set_label(q["id"])
        if label:
            q["label"] = label
        note = study_notes.get(str(q["id"]))
        if note:
            q["study"] = note
    OUT.write_text(json.dumps(questions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(questions)} questions to {OUT}")


if __name__ == "__main__":
    main()
