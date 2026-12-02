import math, json
from fractions import Fraction as F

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

def best_ratio(x: F, max_den: int) -> F:
    best = None
    for q in range(1, max_den+1):
        p = round(float(x)*q)
        e = abs(F(p,q)-x)
        if best is None or e < best[1]: best = (F(p,q), e)
    return best[0]

ENC = {
 'Babylonian': lambda x: round_places(x, 60, 3),
 'Egyptian':   lambda x: greedy_unit(x, 5),
 'Greek':      lambda x: best_ratio(x, 1000),
 'Indian':     lambda x: round_places(x, 10, 5),
 'Chinese':    lambda x: round_places(x, 10, 3),
 'Maya':       lambda x: round_places(x, 20, 2),
}
names = list(ENC)
values = {'sqrt2': F(math.isqrt(2*10**30), 10**15), 'pi': F(314159265358979323846, 10**20)}

out = {}
for vname, v in values.items():
    matrix = {}
    for s in names:
        vs = ENC[s](v)
        row = {}
        for d in names:
            vd = ENC[d](vs)               # decode source value into destination
            sq_d = vd*vd                  # fixed transformation in destination (exact)
            back = ENC[s](sq_d)           # convert back to source budget
            ref = ENC[s](vs*vs)           # source's own squared value at source budget
            err = abs(float(back - ref))
            row[d] = {'roundtrip_error': f"{err:.3e}", 'exact_recovery': err == 0}
        matrix[s] = row
    out[vname] = matrix

# symmetry + coarsest-link checks on sqrt2
sym = []
for i, s in enumerate(names):
    for d in names[i+1:]:
        e1 = float(out['sqrt2'][s][d]['roundtrip_error']); e2 = float(out['sqrt2'][d][s]['roundtrip_error'])
        sym.append({'pair': f'{s}<->{d}', 'S_to_D_to_S': f"{e1:.3e}", 'D_to_S_to_D': f"{e2:.3e}", 'symmetric': e1 == e2})
out['symmetry_sqrt2'] = sym
print(json.dumps(out, indent=1))
json.dump(out, open('dimath_ancient_004_output.json','w'), indent=1)
