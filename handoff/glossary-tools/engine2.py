import re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
import engine as E
from collections import defaultdict

PAT = []
for e in E.DICT:
    pats = []
    for a in sorted(e['aliases'], key=len, reverse=True):
        if a in E.IGNORE:
            continue
        pats.append((a, re.compile(r'(?<![A-Za-z0-9])' + re.escape(a) + r'(?![A-Za-z0-9])')))
    PAT.append((e, pats))

def fast_matches(q):
    text = E.opts_text(q)
    found = []
    for e, pats in PAT:
        for a, p in pats:
            m = p.search(text)
            if m:
                found.append((m.start(), e, a))
                break
    found.sort(key=lambda x: x[0])
    return found

E.matches_for = fast_matches

def masked_remainder(q):
    text = E.opts_text(q)
    chars = list(text)
    for e, pats in PAT:
        for a, p in pats:
            for m in p.finditer(text):
                for i in range(m.start(), m.end()):
                    chars[i] = ' '
    return ''.join(chars)

def cmd_report(lo, hi):
    qs = [q for q in E.load_questions() if lo <= q['id'] <= hi and (q.get('study') or {}).get('format') == 2]
    cand = defaultdict(set)
    CAP = re.compile(r"\b[A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)*(?:\s+(?:[A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)*|\([A-Za-z0-9 ]+\)))*")
    for q in qs:
        rem = masked_remainder(q)
        for m in CAP.finditer(rem):
            s = m.group(0).strip()
            if len(s) >= 3:
                cand[s].add(q['id'])
    items = sorted(cand.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    for s, ids in items:
        print(f"{len(ids)}\t{s}\t{','.join(map(str, sorted(ids)[:5]))}")
    print('TOTAL', len(items), file=sys.stderr)

if __name__ == '__main__':
    mode = sys.argv[1]
    lo, hi = (1, 474)
    if len(sys.argv) > 3:
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
    if mode == 'report':
        cmd_report(lo, hi)
    elif mode == 'apply':
        E.cmd_apply(lo, hi)
    elif mode == 'dry':
        E.cmd_apply(lo, hi, dry=True)
