# Recompute capture 106 Ex.4 toy threshold table. S(I) = A*rho_DM - B*I*rho_DE; A=1, rho_DM=0.85, rho_DE=0.15, B=6.
A, rDM, rDE, B = 1, 0.85, 0.15, 6
Ic = A*rDM/(B*rDE)
print(f"I_c = {Ic:.5f}  (capture: 0.94444)")
for I in (0.0, 0.25, 0.5, 0.75, Ic, 0.95, 1.0):
    print(f"  I={I:.5f}  S={A*rDM - B*I*rDE:+.3f}")
print("capture table: 0.850, 0.625, 0.400, 0.175, 0 at I_c, -0.005 at 0.95, -0.050 at 1.00")
