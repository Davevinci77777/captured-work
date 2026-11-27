# Recompute capture 047's checkable points (NS-009-L2 defects; TVM-1; adaptive-power scaling).
import sympy as sp
E, a, b, c, nu, C, cv = sp.symbols('E a b c nu C cv', positive=True)
# (1) max of E^{1/2}/(1+aE): at E=1/a, value 1/(2 sqrt(a))
f = sp.sqrt(E)/(1+a*E)
crit = sp.solve(sp.diff(f, E), E)
print("crit points of sqrt(E)/(1+aE):", crit, " value:", [sp.simplify(f.subs(E, x)) for x in crit])
print("=> coeff nu - c*f positive for all E iff nu > c/(2*sqrt(a)) — condition the paste never states.")
# (2) theta*S with theta = aS/(1+bE): = a S^2/(1+bE) >= 0 (sign of S destroyed)
S = sp.symbols('S', real=True)
print("theta*S =", sp.simplify((a*S/(1+b*E))*S), " >= 0 for a,b,E >= 0 — self-amplifying, cannot damp.")
# (3) adaptive power: E^3/(1+b E^2) ~ E/b at large E; max of aE/(1+bE^2) = a/(2 sqrt(b)) at E=1/sqrt(b)
g = a*E/(1+b*E**2)
crit2 = sp.solve(sp.diff(g, E), E)
print("crit of aE/(1+bE^2):", crit2, " value:", [sp.simplify(g.subs(E, x)) for x in crit2])
print("asymptote E^3/(1+bE^2) / E ->", sp.limit(E**3/(1+b*E**2)/E, E, sp.oo))
# (4) F(E) = -cv E + C E^3/(1+b E^2) ~ (-cv + C/b) E  -> stabilizing needs b > C/cv
Fexpr = -cv*E + C*E**3/(1+b*E**2)
print("F(E)/E ->", sp.limit(Fexpr/E, E, sp.oo), " => need b > C/cv for F<0 at large E.")
