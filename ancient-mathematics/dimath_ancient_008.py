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
values = {'sqrt5': F(math.isqrt(5*10**30), 10**15), 'sqrt7': F(math.isqrt(7*10**30), 10**15),
          '1/11': F(1,11), '13/17': F(13,17), '100/99': F(100,99), '7/13': F(7,13),
          '1/81': F(1,81), '999/1000': F(999,1000), '5/6': F(5,6), '123/100': F(123,100)}
transforms = {'squaring': lambda x: x*x, 'reciprocal': lambda x: 1/x}
IDENT = lambda x: x

def signed_err(v, s, d, T):
    vs = ENC[s](v); ref = ENC[s](T(vs))
    vd = ENC[d](vs); back = ENC[s](T(vd))
    return back - ref

def frac_str(f): return f"{f.numerator}/{f.denominator}"

out = {}
for tname, T in transforms.items():
    confusion = Counter(); exceptions = []; records = []
    for vname, v in values.items():
        eps = {s: abs(ENC[s](v) - v) for s in names}
        for s in names:
            for d in names:
                ei = signed_err(v, s, d, IDENT)
                direction = 'fine_to_coarse' if eps[s] < eps[d] else ('coarse_to_fine' if eps[s] > eps[d] else 'equal_precision')
                # PREDICTION (before transformed outcome)
                if ei == 0 and direction == 'coarse_to_fine': pred = 'destroyed-risk'
                elif ei != 0 and direction == 'fine_to_coarse': pred = 'restored-possible'
                else: pred = 'neither'
                et = signed_err(v, s, d, T)
                if ei == 0 and et == 0: obs = 'preserved'
                elif ei != 0 and et == 0: obs = 'restored'
                elif ei == 0 and et != 0: obs = 'destroyed'
                elif abs(et) < abs(ei): obs = 'reduced'
                elif abs(et) > abs(ei): obs = 'increased'
                else: obs = 'unchanged'
                confusion[(pred, obs)] += 1
                rec = {'value': vname, 'pair': f'{s}->{d}', 'direction': direction,
                       'eps_source': frac_str(eps[s]), 'eps_dest': frac_str(eps[d]),
                       'e_identity': frac_str(ei), 'e_transformed': frac_str(et),
                       'delta_e': frac_str(et-ei), 'delta_abs_e': frac_str(abs(et)-abs(ei)),
                       'predicted': pred, 'observed': obs}
                records.append(rec)
                if (obs == 'restored' and pred != 'restored-possible') or (obs == 'destroyed' and pred != 'destroyed-risk'):
                    exceptions.append(rec)
    out[tname] = {'confusion_matrix': {f"{k[0]}|{k[1]}": v for k, v in sorted(confusion.items())},
                  'exceptions': exceptions, 'records': records}
print(json.dumps({t: out[t]['confusion_matrix'] for t in out}, indent=1))
json.dump(out, open('dimath_ancient_008_output.json','w'), indent=1)
