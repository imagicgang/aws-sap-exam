import json, re, sys, glob, importlib, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
FRONT = HERE.parents[1] / 'front-end'  # repo root = handoff/glossary-tools/../..
DATA = FRONT / 'data'

IGNORE = {"Streams", "Stream", "streams", "bucket", "buckets", "peering", "versioning", "Versioning", "NAT",
          "Lifecycle Manager", "SG", "RI", "RIs", "Backup", "Peer VPC"}
# (keep the above list small; aliases in IGNORE are skipped in matching only)

def load_dict():
    entries = []
    for n in range(1, 30):
        p = HERE / f'gd{n}.py'
        if not p.exists():
            continue
        mod = importlib.import_module(f'gd{n}')
        for name in dir(mod):
            if re.fullmatch(r'G\d+', name):
                entries += getattr(mod, name)
    seen = set(); out = []
    for term, aliases, long_th, short_th in entries:
        if term in seen:
            continue
        seen.add(term)
        out.append({"term": term, "aliases": aliases, "long": long_th, "short": short_th})
    return out

DICT = load_dict()

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def opts_text(q):
    return ' | '.join(norm(o['text']) for o in q['options'])

def find_alias(entry, text):
    for a in sorted(entry['aliases'], key=len, reverse=True):
        if a in IGNORE:
            continue
        if re.search(r'(?<![A-Za-z0-9])' + re.escape(a) + r'(?![A-Za-z0-9])', text):
            return a
    return None

def matches_for(q):
    text = opts_text(q)
    found = []
    for e in DICT:
        a = find_alias(e, text)
        if a:
            pos = re.search(r'(?<![A-Za-z0-9])' + re.escape(a) + r'(?![A-Za-z0-9])', text).start()
            found.append((pos, e, a))
    found.sort(key=lambda x: x[0])
    return found

def covered_by_glossary(e, glossary):
    keys = [e['term'].lower()] + [a.lower() for a in e['aliases'] if len(a) >= 3 and a not in IGNORE]
    for g in glossary:
        t = g['term'].lower()
        if any(k in t for k in keys) or any(t in k for k in [e['term'].lower()]):
            return True
    return False

def covered_by_text(e, plain):
    keys = [e['term'].lower()] + [a.lower() for a in e['aliases'] if a not in IGNORE]
    for k in keys:
        if re.search(r'(?<![a-z0-9])' + re.escape(k) + r'(?![a-z0-9])', plain):
            return True
    return False

def enrich_note(q, note):
    found = matches_for(q)
    gl = list(note.get('sourceGlossaryTh') or [])
    terms = list(note.get('sourceTermsEn') or [])
    added_g = 0
    for pos, e, a in found:
        if not covered_by_glossary(e, gl):
            gl.append({"term": e['term'], "meaning": e['long']})
            added_g += 1
        if not any(a.lower() in t.lower() for t in terms):
            terms.append(a)
    lines = (note.get('shortNoteTh') or '').split('\n')
    header = lines[0] if lines and lines[0].startswith('สรุปศัพท์') else 'สรุปศัพท์ (รายละเอียดด้านล่าง):'
    body = lines[1:] if lines and lines[0].startswith('สรุปศัพท์') else lines
    bullets = [l for l in body if l.strip().startswith('•') and 'ตัวหลอก' not in l]
    tails = [l for l in body if 'ตัวหลอก' in l]
    plain = '\n'.join(bullets).replace('**', '').lower()
    added_s = 0
    for pos, e, a in found:
        if not covered_by_text(e, plain):
            bullets.append(f"• **{e['term']}** {e['short']}")
            plain += ' ' + e['term'].lower()
            added_s += 1
    new_short = '\n'.join([header] + bullets + tails)
    note = dict(note)
    note['sourceGlossaryTh'] = gl
    note['sourceTermsEn'] = terms
    note['shortNoteTh'] = new_short
    return note, added_g, added_s, [e['term'] for _, e, _ in found]

def load_questions():
    return json.loads((FRONT / 'data/questions.json').read_text(encoding='utf-8'))

def cmd_report(lo, hi):
    qs = [q for q in load_questions() if lo <= q['id'] <= hi and (q.get('study') or {}).get('format') == 2]
    from collections import Counter, defaultdict
    cand = defaultdict(list)
    CAP = re.compile(r"\b(?:[A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)*|[A-Za-z]+[0-9]+[A-Za-z0-9]*)(?:\s+(?:[A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)*|\([A-Z][A-Za-z0-9 ]*\)))*")
    for q in qs:
        t = opts_text(q)
        for m in CAP.finditer(t):
            s = m.group(0).strip()
            if len(s) < 3:
                continue
            if any(find_alias(e, s) for e in DICT) or any(s in e['aliases'] for e in DICT):
                continue
            cand[s].append(q['id'])
    items = sorted(cand.items(), key=lambda kv: (-len(set(kv[1])), kv[0]))
    for s, ids in items:
        print(f"{len(set(ids))}\t{s}\t{','.join(map(str, sorted(set(ids))[:6]))}")
    print('TOTAL', len(items), file=sys.stderr)

def cmd_apply(lo, hi, dry=False):
    qs = {q['id']: q for q in load_questions()}
    total = [0, 0, 0]
    for f in sorted(DATA.glob('study-notes-*.json')):
        raw = f.read_text(encoding='utf-8')
        data = json.loads(raw)
        changed = False
        for k in list(data):
            qid = int(k)
            if not (lo <= qid <= hi) or data[k].get('format') != 2 or qid not in qs:
                continue
            new, ag, as_, terms = enrich_note(qs[qid], data[k])
            total[0] += ag; total[1] += as_; total[2] += 1
            if new != data[k]:
                data[k] = new
                changed = True
        if changed and not dry:
            f.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'notes={total[2]} glossary_added={total[0]} short_bullets_added={total[1]}')

if __name__ == '__main__':
    mode = sys.argv[1]
    lo, hi = (1, 474)
    if len(sys.argv) > 3:
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
    if mode == 'report':
        cmd_report(lo, hi)
    elif mode == 'apply':
        cmd_apply(lo, hi)
    elif mode == 'dry':
        cmd_apply(lo, hi, dry=True)
    elif mode == 'count':
        print('dict entries:', len(DICT))
