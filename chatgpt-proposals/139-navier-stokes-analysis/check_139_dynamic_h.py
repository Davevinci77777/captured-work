import sys, io
import numpy as np
sys.path.insert(0, "workspace/copilot-chats/chatgpt-capture/code")
from dynamic_vessel_universe_as_captured_139 import DynamicVesselUniverse

# 1) H(t) table from the code's own formula at its five step times
eng = DynamicVesselUniverse(total_dimensions=1000, chunk_size=1000)
print("H(t) table (code formula):")
for t in np.linspace(0.1, 5.0, 5):
    dm = np.exp(-0.04 * t); de = 0.1 + (1.0 - np.exp(-0.06 * t))
    print(f"  t={t:.3f}  rho_DM={dm:.4f}  rho_DE={de:.4f}  H={eng.calculate_dynamic_h(dm, de):.4f}")

# 2) Analytic eruption bound: |z| <= sqrt(rho_DM^2 + rho_DE^2); leak*(1-harmony) <= |z|/1.61803
print("\nEruption bound check (max possible leak*(1-harmony) vs M_crit=1.8):")
for t in np.linspace(0.1, 5.0, 5):
    dm = np.exp(-0.04 * t); de = 0.1 + (1.0 - np.exp(-0.06 * t))
    print(f"  t={t:.3f}  max|z|={np.hypot(dm, de):.4f}  bound={np.hypot(dm, de)/1.61803:.4f}  < 1.8 -> eruptions impossible")

# 3) Reduced run of the captured code itself (small lattice, same code path)
print("\nReduced run of captured code (total_dimensions=200000, chunk_size=50000):")
buf = io.StringIO(); old = sys.stdout; sys.stdout = buf
e2 = DynamicVesselUniverse(total_dimensions=200_000, chunk_size=50_000)
e2.execute_dynamic_stream(execution_steps=5)
sys.stdout = old
print(buf.getvalue())
