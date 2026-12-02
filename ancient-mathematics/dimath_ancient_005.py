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
values = {'sqrt2': F(math.isqrt(2*10**30), 10**15), 'pi': F(314159265358979323846, 10**20),
          '1/7': F(1,7), '22/7': F(22,7), '355/113': F(355,113), '1/3': F(1,3)}
transforms = {'identity': lambda x: x, 'squaring': lambda x: x*x, 'reciprocal': lambda x: 1/x}

out = {}
for vname, v in values.items():
    out[vname] = {}
    for tname, T in transforms.items():
        exact = 0; total = 0; matrix = {}
        for s in names:
            vs = ENC[s](v); ref = ENC[s](T(vs))
            row = {}
            for d in names:
                vd = ENC[d](vs); back = ENC[s](T(vd))
                err = abs(back - ref)
                row[d] = {'error_exact_rational': f"{float(err):.3e}", 'exact': err == 0}
                total += 1; exact += (err == 0)
            matrix[s] = row
        out[vname][tname] = {'matrix': matrix, 'exact_count_auto': exact, 'of': total}

# summary: encoding loss (identity) vs transformation-added loss
summary = {}
for vname in values:
    summary[vname] = {}
    for tname in transforms:
        summary[vname][tname] = out[vname][tname]['exact_count_auto']
out['summary_exact_counts'] = summary
print(json.dumps(summary, indent=1))
json.dump(out, open('dimath_ancient_005_output.json','w'), indent=1)
