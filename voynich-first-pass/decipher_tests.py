import re, random, math, json
from collections import Counter, defaultdict

random.seed(20261202)
# --- parse corpus (same as first_pass.py) ---
words = []
for line in open('RF1a-n.txt'):
    line = line.rstrip('\n')
    m = re.match(r'^<f[^>]+>\s+(.*)$', line)
    if not m: continue
    txt = m.group(1)
    if txt.startswith('<!'): continue
    txt = re.sub(r'\{[^}]*\}', '', txt)
    txt = txt.replace('<->', '.')
    for w in re.split(r'[.,\-]', txt):
        w = w.strip()
        if w: words.append(w)
chars = ''.join(words)
print(f"tokens={len(words)} types={len(set(words))} chars={len(chars)}")

def ic(s):
    n = len(s); c = Counter(s)
    return sum(v*(v-1) for v in c.values()) / (n*(n-1))

def stats(ws):
    ch = ''.join(ws)
    out = {}
    out['ic'] = ic(ch)
    # positional: fraction of top-3 chars in first vs last position
    firsts = Counter(w[0] for w in ws); lasts = Counter(w[-1] for w in ws)
    out['first_top3_share'] = sum(v for _, v in firsts.most_common(3)) / len(ws)
    out['last_top3_share'] = sum(v for _, v in lasts.most_common(3)) / len(ws)
    out['adj_repeat_rate'] = sum(1 for a, b in zip(ws, ws[1:]) if a == b) / (len(ws)-1)
    types = Counter(ws)
    out['hapax_rate'] = sum(1 for v in types.values() if v == 1) / len(types)
    # Heaps beta: V at n/4, n/2, n
    def types_at(k): return len(set(ws[:k]))
    n = len(ws)
    out['heaps_beta'] = (math.log(types_at(n)) - math.log(types_at(n//4))) / (math.log(n) - math.log(n//4))
    return out

def kasiski(s, n=4):
    pos = defaultdict(list)
    for i in range(len(s)-n+1): pos[s[i:i+n]].append(i)
    spacings = []
    for v in pos.values():
        for a, b in zip(v, v[1:]): spacings.append(b-a)
    if not spacings: return {}
    gcds = Counter()
    for d in spacings:
        for g in range(2, 31):
            if d % g == 0: gcds[g] += 1
    total = len(spacings)
    return {g: round(c/total, 3) for g, c in gcds.most_common(5)}

res = {}
res['voynich'] = stats(words)
res['voynich']['kasiski_top'] = kasiski(chars)
# null (a) character shuffle
ch_list = list(chars); random.shuffle(ch_list)
shuf_words = []
i = 0
for w in words:
    shuf_words.append(''.join(ch_list[i:i+len(w)])); i += len(w)
res['null_char_shuffle'] = stats(shuf_words)
res['null_char_shuffle']['kasiski_top'] = kasiski(''.join(shuf_words))
# null (b) word shuffle
ws2 = words[:]; random.shuffle(ws2)
res['null_word_shuffle'] = stats(ws2)
# null (c) markov bigram generation, same char count, word lengths resampled from Voynich
trans = defaultdict(Counter)
for a, b in zip(chars, chars[1:]): trans[a][b] += 1
def gen_char(prev):
    c = trans[prev]; tot = sum(c.values()); r = random.random()*tot; acc = 0
    for k, v in c.items():
        acc += v
        if r <= acc: return k
    return prev
mk = [random.choice(chars)]
while len(mk) < len(chars): mk.append(gen_char(mk[-1]))
mk = ''.join(mk)
mk_words = []; i = 0
for w in words:
    mk_words.append(mk[i:i+len(w)]); i += len(w)
res['null_markov'] = stats(mk_words)
res['null_markov']['kasiski_top'] = kasiski(mk)

print(json.dumps(res, indent=1))
json.dump(res, open('decipher_tests_output.json','w'), indent=1)
