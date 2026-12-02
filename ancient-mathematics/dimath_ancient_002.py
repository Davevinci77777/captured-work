import math, json
from fractions import Fraction as F

sqrt2_hi = F(math.isqrt(2*10**30), 10**15)  # high-precision rational sqrt2 (floor at 1e-15)
true_f = math.sqrt(2)

def encode_places(x: F, base: int, places: int):
    # encode rational x into `places` fractional places of `base`, round-half-up on the last place; return (digits, decoded Fraction)
    scaled = x * (base**places)
    n = scaled.numerator // scaled.denominator
    if scaled - n >= F(1,2): n += 1
    digits = []
    m = n
    for _ in range(places+1):
        digits.append(m % base); m //= base
    digits = digits[::-1]
    return digits, F(n, base**places)

def best_ratio(x: F, max_den: int):
    best = None
    for q in range(1, max_den+1):
        p = round(float(x)*q)
        e = abs(F(p,q)-x)
        if best is None or e < best[1]: best = (F(p,q), e)
    return best[0]

def greedy_unit(x: F, terms: int):
    rem = x; dens = []
    for _ in range(terms):
        if rem <= 0: break
        n = -(-rem.denominator // rem.numerator) if rem.numerator else 1
        n = math.ceil(1/float(rem)) if rem > 0 else 1
        # exact ceil of 1/rem:
        n = (rem.denominator + rem.numerator - 1)//rem.numerator
        dens.append(n); rem -= F(1,n)
    return dens, sum((F(1,n) for n in dens), F(0))

systems = {}
# Babylonian: native digits from tablet
bab_N = 1*60**3 + 24*60**2 + 51*60 + 10
systems['Babylonian'] = {'native': f'N={bab_N}/60^3', 'd': F(bab_N, 60**3), 'grade': 'historical artifact'}
# Egyptian: greedy unit fractions of sqrt2 (5 terms) as encoding; value exact rational
dens, egy = greedy_unit(sqrt2_hi, 5)
systems['Egyptian'] = {'native': f'unit fractions {dens}', 'd': egy, 'grade': 'constructed (modern greedy)'}
# Greek: best ratio den<=100
systems['Greek'] = {'native': '99/70', 'd': F(99,70), 'grade': 'historical method'}
# Indian Sulba
systems['Indian'] = {'native': '1+1/3+1/12-1/408', 'd': 1 + F(1,3) + F(1,12) - F(1,408), 'grade': 'historical artifact'}
# Chinese decimal 4 places (1.414 -> encode sqrt2 at 3 fractional places as on record: 1.414)
systems['Chinese'] = {'native': '1414/1000', 'd': F(1414,1000), 'grade': 'illustrative rounding'}
# Maya vigesimal digits [1,8,5]
systems['Maya'] = {'native': 'digits [1,8,5] base20', 'd': F(1*400+8*20+5, 400), 'grade': 'constructed illustration'}

out = {}
for name, s in systems.items():
    d = s['d']
    rep_err = abs(float(d) - true_f)
    rec = abs(d*d - 2)  # exact rational
    predicted = 2*true_f*rep_err
    ratio = float(rec)/predicted if predicted else 0
    out[name] = {'native': s['native'], 'd_decimal': round(float(d), 8),
        'representation_error': f"{rep_err:.3e}",
        'native_recoverability_|d2-2|_exact': f"{float(rec):.3e}",
        'error_propagation_ratio (actual/predicted)': round(ratio, 4),
        'relationship_preserved_natively': bool(abs(ratio-1) < 0.01 or rep_err == 0),
        'grade': s['grade']}

# encode->decode round trips at digit budgets
rt = {}
for name, base, places in [('Babylonian',60,3), ('Maya',20,2), ('Chinese',10,3)]:
    digits, dec = encode_places(sqrt2_hi, base, places)
    rt[name] = {'digits': digits, 'decoded': round(float(dec),8), 'roundtrip_error_vs_true': f"{abs(float(dec)-true_f):.3e}"}
rt['Greek'] = {'ratio': str(best_ratio(sqrt2_hi, 100)), 'roundtrip_error_vs_true': f"{abs(float(best_ratio(sqrt2_hi,100))-true_f):.3e}"}
rt['Egyptian'] = {'denominators': dens, 'roundtrip_error_vs_true': f"{abs(float(egy)-true_f):.3e}"}
out['encode_decode_roundtrips'] = rt

# cross-system: Babylonian value -> Maya (2 places) -> Babylonian (3 places)
bab = systems['Babylonian']['d']
_, maya_enc = encode_places(bab, 20, 2)
_, back = encode_places(maya_enc, 60, 3)
out['cross_system_babylonian_maya_babylonian'] = {
  'maya_intermediate': round(float(maya_enc),8), 'back_in_babylonian': round(float(back),8),
  'roundtrip_error_vs_original_babylonian': f"{abs(float(back-bab)):.3e}"}
out['exactness'] = {'2_representable_exactly_in_all_six': True, 'd_representable_exactly_in_any': False}
print(json.dumps(out, indent=1))
json.dump(out, open('dimath_ancient_002_output.json','w'), indent=1)
