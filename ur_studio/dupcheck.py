#!/usr/bin/env python3
"""EP82 duplicate gate: on-screen text vs. every archived spec, both trees."""
import json, glob, re, unicodedata

def norm(s):
    s = unicodedata.normalize('NFKD', s or '').lower()
    return re.sub(r'[^a-z0-9 ]', '', s).strip()

corpus = {}
for p in glob.glob('/home/user/ur_studio/ep*_spec.json') + glob.glob('/home/user/ur_repo/ur_studio/ep*_spec.json'):
    ep = re.search(r'ep(\d+)', p).group(1)
    if ep in ('82',):
        continue
    try:
        d = json.load(open(p))
    except Exception:
        continue
    strs = []
    for k in ('title', 'tagline', 'cta', 'outro_sub'):
        if isinstance(d.get(k), str):
            strs.append(d[k])
    for c in d.get('chapters', []):
        for k in ('title', 'sub'):
            if isinstance(c.get(k), str):
                strs.append(c[k])
        for s in c.get('shots', []):
            for k in ('caption', 'note'):
                if isinstance(s.get(k), str):
                    strs.append(s[k])
    for s in strs:
        corpus.setdefault(norm(s), set()).add('EP' + ep)
N = len(corpus)

spec = json.load(open('/home/user/ur_studio/ep82_spec.json'))
mine = []
for k in ('title', 'tagline', 'cta', 'outro_sub'):
    mine.append((k, spec[k]))
for c in spec['chapters']:
    for i, s in enumerate(c['shots'], 1):
        mine.append((f"{c['id']}.{i}", s['caption']))

exact, sub, internal = [], [], []
seen = {}
for tag, txt in mine:
    n = norm(txt)
    if n in corpus:
        exact.append((tag, txt, sorted(corpus[n])))
    else:
        for cn, eps in corpus.items():
            if len(cn) > 20 and (cn in n or n in cn):
                sub.append((tag, txt, sorted(eps)))
    if n in seen:
        internal.append((tag, txt, seen[n]))
    seen[n] = tag

print(f'corpus strings: {N}')
print(f'EP82 strings:   {len(mine)}')
print(f'exact: {len(exact)}')
for e in exact:
    print('  EXACT', e)
print(f'substring(len>20): {len(sub)}')
for e in sub[:20]:
    print('  SUB', e)
print(f'internal dups: {len(internal)}')
for e in internal:
    print('  INT', e)
