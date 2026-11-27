import numpy as np
from scipy.integrate import quad

def evaluate_effective_tensor(alpha_1, lambda_dq, gamma_q, k=1.0e18, yc=3.6e-17):
    def integrand_rho(y):
        warp = np.exp(-4 * k * y)
        phi_1 = np.exp(2 * k * y) * np.cos(alpha_1 * k * y)
        return warp * (0.5 * (alpha_1 * k)**2 * phi_1**2 + lambda_dq * phi_1**2)

    def integrand_p(y):
        warp = np.exp(-4 * k * y)
        phi_1 = np.exp(2 * k * y) * np.cos(alpha_1 * k * y)
        return warp * (0.5 * (alpha_1 * k)**2 * phi_1**2 - gamma_q * phi_1**2)

    rho_eff, _ = quad(integrand_rho, 0, yc)
    p_eff, _ = quad(integrand_p, 0, yc)
    w_eff = p_eff / rho_eff if rho_eff != 0 else 0.0
    cs2 = 1.0 / 3.0 + (gamma_q / (alpha_1 * k)**2) if alpha_1 != 0 else 0.0
    return {"rho_eff": rho_eff, "p_eff": p_eff, "w_eff": w_eff, "cs2": cs2}

results = evaluate_effective_tensor(alpha_1=0.4987, lambda_dq=0.12, gamma_q=0.05)
print(f"Energy Density (rho_eff): {results['rho_eff']:.6e}")
print(f"Pressure (p_eff): {results['p_eff']:.6e}")
print(f"Equation of State (w_eff): {results['w_eff']:.4f}")
print(f"Sound Speed Squared (c_s^2): {results['cs2']:.4f}")
print("full precision:", results)
