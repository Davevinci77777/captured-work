# Recompute capture 202's H0 downstream conversions (72.5 km/s/Mpc).
H = 72.5  # km/s/Mpc
Mpc_m = 3.0856775814913673e22
Hs = H * 1000 / Mpc_m
print(f"H* = {Hs:.4e} s^-1  (capture: 2.349e-18)")
print(f"12 H*^2 = {12*Hs**2:.4e} s^-2  (capture: 6.62e-35)")
print(f"73.0 = 67.4 + 5.6 -> {67.4+5.6} (arithmetic trivial; the +5.6 has no derivation in the recovered record — capture's finding)")
