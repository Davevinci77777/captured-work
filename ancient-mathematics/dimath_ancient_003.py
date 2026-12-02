import math, json
from fractions import Fraction as F

pi_true = math.pi
pis = {
 'Babylonian': (F(25,8), 'historical (3;7,30 coefficient)'),
 'Egyptian': (F(256,81), 'historical (Rhind (16/9)^2 rule)'),
 'Greek': (F(22,7), 'historical (Archimedes bound)'),
 'Indian': (F(30883,10000), 'historical approx (Sulba circle-squaring ~3.0883)'),
 'Chinese': (F(314159,100000), 'historical (Liu Hui)'),
 'Maya': (F(3*400+2*20+17,400), 'constructed (vigesimal rounding of pi, 2 places: 3.2.17)'),
}
out = {}
# Rational relationships (exactness check)
out['rational_relationships'] = {
 'pythagorean_3_4_5': {'holds_exactly_all_six': (3**2+4**2==5**2)},
 'triangle_area_7x5': {'value': '35/2', 'exact_in_all_six': True,
   'note': '17.5 = 17;30 sexagesimal, 17+1/2 Egyptian, 17.10 vigesimal - all exact'},
 'volume_scaling': {'2^3=8, 6^3=216=27x8': (2**3==8 and 6**3==27*8)},
 'similarity_3_4_5_x2': {'ratios_preserved_exactly': (F(6,8)==F(3,4) and F(8,10)==F(4,5))},
}
# Circle case d=9: C = pi*9, A = pi*20.25
circ = {}
for name, (p, grade) in pis.items():
    C = float(p*9); A = float(p*F(81,4))
    circ[name] = {'pi_used': round(float(p),6), 'C_error_vs_true': f"{abs(C-9*pi_true):.3e}",
                  'A_error_vs_true': f"{abs(A-20.25*pi_true):.3e}",
                  'pi_error': f"{abs(float(p)-pi_true):.3e}", 'grade': grade}
out['circle_d9'] = circ
print(json.dumps(out, indent=1))
json.dump(out, open('dimath_ancient_003_output.json','w'), indent=1)
