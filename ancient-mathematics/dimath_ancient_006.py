import math, json
from fractions import Fraction as F
from collections import Counter

def round_places(x: F, base: int, places: int) -> F:
    scaled = x * (base**places)
    n = scaled.numerator // scaled.denominator
    if scaled - n >= F(1,2): n += 1
    return F(n, base**places)

def greedy_unit(x: F, terms: int) -> F:
    rem = x; total = F(0)
    for _ in range(terms):
        if rem <= 0: break
        n = (rem.denominator + rem.numerator - 1)//rem.numerator
        total += F(1,n); rem -= F(1,n)
    return total

def best_ratio_exact(x: F, max_den: int) -> F:
    # exact rational rounding for numerator: p = floor(x*q + 1/2)
    best = None
    for q in range(1, max_den+1):
        t = x*q + F(1,2)
        p = t.numerator // t.denominator
        e = abs(F(p,q)-x)
        if best is None or e < best[1]: best = (F(p,q), e)
    return best[0]

ENC = {
 'Babylonian': lambda x: round_places(x, 60, 3),
 'Egyptian':   lambda x: greedy_unit(x, 5),
 'Greek':      lambda x: best_ratio_exact(x, 1000),
 'Indian':     lambda x: round_places(x, 10, 5),
 'Chinese':    lambda x: round_places(x, 10, 3),
 'Maya':       lambda x: round_places(x, 20, 2),
}
names = list(ENC)
# effective precision rank (finer = higher): by typical representation error scale
rank = {'Egyptian': 6, 'Greek': 5, 'Babylonian': 4, 'Indian': 3, 'Chinese': 2, 'Maya': 1}
values = {'sqrt2': F(math.isqrt(2*10**30), 10**15), 'pi': F(314159265358979323846, 10**20),
          '1/7': F(1,7), '22/7': F(22,7), '355/113': F(355,113), '1/3': F(1,3)}
transforms = {'squaring': lambda x: x*x, 'reciprocal': lambda x: 1/x}
IDENT = lambda x: x

def signed_err(v, s, d, T):
    vs = ENC[s](v); ref = ENC[s](T(vs))
    vd = ENC[d](vs); back = ENC[s](T(vd))
    return back - ref

out = {}
for tname, T in transforms.items():
    classes = Counter(); cond = Counter(); cases = []
    for vname, v in values.items():
        for s in names:
            for d in names:
                ei = signed_err(v, s, d, IDENT); et = signed_err(v, s, d, T)
                if ei == 0 and et == 0: c = 'preserved'
                elif ei != 0 and et == 0: c = 'restored'
                elif ei == 0 and et != 0: c = 'destroyed'
                elif abs(et) < abs(ei): c = 'reduced'
                elif abs(et) > abs(ei): c = 'increased'
                else: c = 'unchanged'
                classes[c] += 1
                direction = 'fine_to_coarse' if rank[s] > rank[d] else ('coarse_to_fine' if rank[s] < rank[d] else 'same')
                cond[(c, direction)] += 1
                if c in ('restored','destroyed'):
                    cases.append({'value': vname, 'pair': f'{s}->{d}', 'class': c,
                                  'identity_err': f"{float(ei):.3e}", 'transformed_err': f"{float(et):.3e}"})
    out[tname] = {'classification_counts': dict(classes),
                  'conditions': {f"{k[0]}|{k[1]}": v for k, v in sorted(cond.items())},
                  'restored_destroyed_cases': cases}
print(json.dumps({t: out[t]['classification_counts'] for t in out}, indent=1))
print(json.dumps({t: out[t]['conditions'] for t in out}, indent=1))
json.dump(out, open('dimath_ancient_006_output.json','w'), indent=1)
