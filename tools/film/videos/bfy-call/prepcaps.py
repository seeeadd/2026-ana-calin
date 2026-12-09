# Aligns captions.txt (her words verbatim, one caption per line) to the word timings of the raw recording and writes
# out/caps_raw.json for caprender.js. Word timings: two faster-whisper reads (medium.en, with small.en for 77.9 to 83.4 s,
# where medium dropped two sentences), kept in words.json next to this file.
import json, re, os
H = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(H, 'words.json'))); M = []
for w in W:
    t = w['w'].strip()
    if t.startswith('-') and M: M[-1]['w'] = M[-1]['w'].strip() + t; M[-1]['e'] = w['e']; continue
    M.append(dict(w, w=t))
lines = [l for l in open(os.path.join(H, 'captions.txt')).read().split('\n') if l and not l.startswith('#')]
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace('hannah', 'ana').replace('kids', 'kits'))
i = 0; caps = []
for l in lines:
    ws = []
    for tok in l.split():
        h = '*' in tok or '^' in tok; pk = '^' in tok; x = tok.replace('*', '').replace('^', '')
        if norm(x) != norm(M[i]['w']) and norm(x) == norm(M[i]['w'] + M[i + 1]['w']):
            M[i]['w'] += M[i + 1]['w']; M[i]['e'] = M[i + 1]['e']; del M[i + 1]
        assert norm(x) == norm(M[i]['w']), (x, M[i]['w'])
        ws.append({'x': x, 't': M[i]['s'], 'e': M[i]['e'], 'h': h, 'pk': pk}); i += 1
    caps.append(ws)
assert i == len(M); json.dump(caps, open(os.path.join(H, 'out', 'caps_raw.json'), 'w')); print('captions', len(caps), 'words', i)
