# Recompute capture 052's gate threshold arithmetic (QGR-REP-003/004 as reported).
import math
beta = 1/math.sqrt(2) + 0.0003
alpha = math.sqrt(1 - beta**2)
dB = 1.0; dA = 10*dB
print(f"|alpha|^2 = {alpha**2:.10f}  (capture: 0.499575646)")
print(f"|beta|^2  = {beta**2:.10f}  (capture: 0.500424354)")
mean = alpha**2*dA + beta**2*dB
print(f"<delta>   = {mean:.10f} delta_B  (capture: 5.4961808134)")
print(f"Gate: unconditional repulsion requires A < -{mean:.10f} delta_B")
