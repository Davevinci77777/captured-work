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
    best = None
    for q in range(1, max_den+1):
        t = x*q + F(1,2); p = t.numerator // t.denominator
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
values = {'sqrt2': F(math.isqrt(2*10**30), 10**15), 'pi': F(314159265358979323846, 10**20),
          '1/7': F(1,7), '22/7': F(22,7), '355/113': F(355,113), '1/3': F(1,3),
          'sqrt3': F(math.isqrt(3*10**30), 10**15), '1/49': F(1,49), '1000/999': F(1000,999), '17/19': F(17,19)}
transforms = {'squaring': lambda x: x*x, 'reciprocal': lambda x: 1/x}
IDENT = lambda x: x

def signed_err(v, s, d, T):
    vs = ENC[s](v); ref = ENC[s](T(vs))
    vd = ENC[d](vs); back = ENC[s](T(vd))
    return back - ref

out = {}
for tname, T in transforms.items():
    classes = Counter(); cond = Counter(); eps_table = {}
    for vname, v in values.items():
        eps = {s: abs(ENC[s](v) - v) for s in names}
        eps_table[vname] = {s: f"{float(eps[s]):.3e}" for s in names}
        for s in names:
            for d in names:
                ei = signed_err(v, s, d, IDENT); et = signed_err(v, s, d, T)
                de = et - ei; dae = abs(et) - abs(ei)
                if ei == 0 and et == 0: c = 'preserved'
                elif ei != 0 and et == 0: c = 'restored'
                elif ei == 0 and et != 0: c = 'destroyed'
                elif abs(et) < abs(ei): c = 'reduced'
                elif abs(et) > abs(ei): c = 'increased'
                else: c = 'unchanged'
                classes[c] += 1
                direction = 'fine_to_coarse' if eps[s] < eps[d] else ('coarse_to_fine' if eps[s] > eps[d] else 'equal_precision')
                cond[(c, direction)] += 1
    out[tname] = {'classification_counts': dict(classes),
                  'conditions_measured_precision': {f"{k[0]}|{k[1]}": v for k, v in sorted(cond.items())},
                  'epsilon_table': eps_table}
print(json.dumps({t: out[t]['classification_counts'] for t in out}, indent=1))
print(json.dumps({t: out[t]['conditions_measured_precision'] for t in out}, indent=1))
json.dump(out, open('dimath_ancient_007_output.json','w'), indent=1)
