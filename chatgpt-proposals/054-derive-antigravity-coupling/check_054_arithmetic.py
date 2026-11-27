# Recompute capture 054 Gate 2 frequency arithmetic (m = h f / c^2; r_s = c/(2 pi f)).
h = 6.62607015e-34; c = 299792458.0
import math
for f in (0.5, 1.5, 2.0):
    m = h*f/c**2
    rs = c/(2*math.pi*f)
    print(f"f={f} Hz  m={m:.5e} kg  r_s={rs:.4e} m  ({rs/1e6:.4f} x10^6 m)")
print("capture: 3.68625e-51 / 1.10587e-50 / 1.47450e-50 kg; 95.42 / 31.81 / 23.85 x10^6 m")
# Gate 3 sign check: V_Phi(r) = -(beta^2/(4 pi M_*^2)) (m1 m2 / r) e^{-m0 r}; F = -dV/dr
# sign of V is negative for any beta != 0 (beta^2 >= 0); attractive. Verified symbolically:
import sympy as sp
r, b, M, m1, m2, m0 = sp.symbols('r b M m1 m2 m0', positive=True)
V = -(b**2/(4*sp.pi*M**2))*(m1*m2/r)*sp.exp(-m0*r)
F = -sp.diff(V, r)
print("F_Phi =", sp.simplify(F))
print("F_Phi sign: negative (attractive) for all positive params since b^2>=0 — Gate 3 FAIL for repulsion stands.")
