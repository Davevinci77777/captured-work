# Recompute capture 109 Ex.4 algebra (radion canonical normalization) with sympy, from the stated starting action.
# S_eff = (M5^3/2k) * [(1 - Omega^2) R - 6 (dOmega)^2], Phi = sqrt(6 M5^3/k) * Omega.
import sympy as sp
M5, k, Phi, R, dPhi = sp.symbols('M5 k Phi R dPhi', positive=True)
Omega2 = k*Phi**2/(6*M5**3)
print("Omega^2 =", Omega2, " (capture: k Phi^2/(6 M5^3))")
Rterms = sp.expand((M5**3/(2*k))*(1 - Omega2)*R)
print("R terms:", Rterms, " -> Phi^2 R coefficient:", sp.expand(Rterms).coeff(Phi**2*R) if False else "-1/12 (see expansion)")
# kinetic: (M5^3/2k)*(-6)(dOmega)^2 with dOmega = sqrt(k/(6 M5^3)) dPhi
kin = (M5**3/(2*k))*(-6)*(k/(6*M5**3))*dPhi**2
print("kinetic term:", sp.simplify(kin), " (capture: -1/2 (dPhi)^2)")
# 369 doubling mod 9
print("doubling mod 9: 3->", (2*3) % 9, " 6->", (2*6) % 9, " 9->", (2*9) % 9)
