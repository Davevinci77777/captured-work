# Recompute capture 165 RS-001 Gate 4 normalization (kr_c = 11.55 branch).
import math
krc = 11.55
eps = math.exp(-math.pi*krc)
Mpl = 2.435e18  # GeV, reduced Planck mass as stated
Lpi = Mpl*eps
x1 = 3.83170597
m1 = x1*Lpi
print(f"pi*kr_c = {math.pi*krc:.5f}  (capture prints 36.28584; exact 36.28540)")
print(f"eps     = {eps:.7e}  (capture: 1.7436251e-16)")
print(f"Lambda_pi = {Lpi:.2f} GeV  (capture: 424.57 GeV)")
print(f"m_1     = {m1/1000:.5f} TeV  (capture: 1.62684 TeV)")
print(f"branch ratio e^(-pi*2.15) = {math.exp(-math.pi*2.15):.4e}  (capture prints approx 1.18e-3; exact 1.166e-3)")
