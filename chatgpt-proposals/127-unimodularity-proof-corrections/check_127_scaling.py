# Recompute capture 127's checkable scaling arithmetic (Route A, NS-INDEPENDENT-001 Sep 11 track).
# Ansatz u = tau^-alpha U(y), y = tau^-gamma x. Verify exponents, balance point, residual norms, L^q coefficient.
from fractions import Fraction as F
# L2 invariance: ||u||_2^2 = tau^{-2a} * tau^{3g} ||U||^2  -> alpha = (3/2) gamma
# operator exponents (power of tau in denominator): dt: a+1 ; adv: 2a+g ; visc: a+2g ; grad p: b+g, b=2a
def exps(g):
    a = F(3,2)*g; b = 2*a
    return a, b, a+1, 2*a+g, a+2*g
for g in (F(1,5), F(2,5), F(1,2)):
    a,b,dt,adv,visc = exps(g)
    print(f"gamma={g} alpha={a} beta={b}  dt:tau^-{dt} adv:tau^-{adv} visc:tau^-{visc}")
# balance dt=adv -> a+1 = 2a+g with a=3g/2 -> 1 = a+g = 5g/2 -> g=2/5, a=3/5
g = F(2,5); a,b,dt,adv,visc = exps(g)
print(f"balance gamma=2/5: dt=adv={dt} (8/5), visc={visc} (7/5) — capture: 8/5, 8/5, 7/5")
# generic forcing norm: leading term tau^{-(a+1)} * Jacobian tau^{(3/2)g} in L2 -> tau^{-1}
print(f"generic ||f||_2 exponent: -({dt}) + (3/2)({g}) = {-(dt) + F(3,2)*g}  -> tau^-1, integral diverges (log)")
# at gamma=2/5 residual (viscous only): tau^{-7/5} * tau^{3/5} = tau^{-4/5}; integral_0^T tau^{-4/5} dtau = 5 T^{1/5}
print(f"residual ||f||_2 exponent at 2/5: -({visc}) + (3/2)({g}) = {-(visc) + F(3,2)*g}  -> tau^-4/5, integral = 5*T^(1/5) < inf")
# jet exponents: nabla_x^m f(0,t) ~ tau^{-(7+2m)/5}
print("jet exponents m=0..3:", [f"-(7+2*{m})/5 = -{F(7+2*m,5)}" for m in range(4)])
# energy identity coefficient: (3/5) - (2/5)(3/2) = 0
print(f"energy identity: 3/5 - (2/5)(3/2) = {F(3,5)-F(2,5)*F(3,2)}  (0 = 0, rules nothing out)")
# L^q identity coefficient 1 - 6/(5q); axisymmetric 7/5 - 6/(5q) > 0 iff q > 6/7
for q in (1, 2, 3):
    print(f"  q={q}: 1-6/(5q) = {1-F(6,5*q)} ; 7/5-6/(5q) = {F(7,5)-F(6,5*q)}")
print(f"7/5 - 6/(5q) > 0 iff q > 6/7 = {float(F(6,7)):.4f}")
# Leray scaling energy decay: alpha=gamma=1/2 -> ||u||_2^2 ~ tau^{-2a+3g} = tau^{1/2} -> 0
print(f"Leray a=g=1/2: ||u||_2^2 ~ tau^({-2*F(1,2)+3*F(1,2)}) -> 0")
