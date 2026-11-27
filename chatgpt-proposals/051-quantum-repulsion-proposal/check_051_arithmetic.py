# Recompute the arithmetic stated in capture 051 (QGR-REP-001/002, as reported in-conversation).
# Formulas/inputs exactly as given in the capture summary. No parameters changed.
beta = 1/2 + 0.0003
alpha = (1 - beta) / 2
dB = 1.0
dA = 10 * dB
d_ef = dB - (alpha / (beta - alpha)) * (dA - dB)
weak = -alpha / (beta - alpha)
print(f"beta={beta} alpha={alpha}")
print(f"delta_ef = {d_ef:.6f} delta_B   (capture: approx -1.060e4 delta_B)")
print(f"delta_ef / delta_A = {d_ef/dA:.4f}   (capture: approx -1.060e3)")
print(f"weak value <Pi_A>_W = {weak:.2f}   (capture: approx -1177.76)")
# Unconditional mean as stated in 051 Ex.4: <delta> = |alpha|^2 dA + |beta|^2 dB
# NOTE: 051's alpha,beta here are amplitudes? capture prints 5.49618; check both readings.
print(f"|alpha|^2*dA+|beta|^2*dB (alpha,beta as given) = {alpha**2*dA + beta**2*dB:.5f}  (capture: 5.49618)")
# 052's corrected parameters (alpha=sqrt(1-beta^2), beta=1/sqrt(2)+0.0003) — cross-check of the same 5.49618
import math
b2 = 1/math.sqrt(2) + 0.0003
a2 = math.sqrt(1 - b2**2)
print(f"052 params: |alpha|^2={a2**2:.9f} |beta|^2={b2**2:.9f} <delta>={a2**2*dA + b2**2*dB:.9f}")
