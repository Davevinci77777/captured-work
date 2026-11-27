import numpy as np
import matplotlib.pyplot as plt
from numpy import sin, cos, pi
#
# ================================================================
# 1. Operators
#
# ================================================================
def C(lambda_grid, t_grid):
    return np.sin(2 * np.pi * t_grid / lambda_grid)

def L(lambda_grid, t_grid):
    return 1 / (1 + np.sin(2 * np.pi * t_grid / lambda_grid)**2)

def G(lambda_grid, t_grid):
    return C(lambda_grid, t_grid)

def A(lambda_grid, t_grid):
    return L(lambda_grid, t_grid) - C(lambda_grid, t_grid)
#
# ================================================================
# 2. Stability Map
#
# ================================================================
def S(lambda_grid, t_grid):
    C_val = C(lambda_grid, t_grid)
    d2L = -2 * (2*pi/lambda_grid)**2 * sin(2*pi*t_grid/lambda_grid) * cos(2*pi*t_grid/lambda_grid) / (1 + C_val**2)**2
    return 1 / (1 + abs(d2L))

def T(lambda_grid, t_grid):
    C_val = C(lambda_grid, t_grid)
    d2C = -(2*pi/lambda_grid)**2 * np.sin(2*np.pi*t_grid/lambda_grid)
    return 1 / (1 + abs(d2C))

def R(lambda_grid, t_grid):
    C_val = C(lambda_grid, t_grid)
    L_val = L(lambda_grid, t_grid)
    return 1 / (1 + abs(-(2*pi/lambda_grid)**2 * C_val - (2*pi/lambda_grid)**2 * L_val * (2*C_val - 1) + np.pi/2)) + 1

def D(lambda_grid, t_grid):
    return 1 / (1 + abs(-(2*pi/lambda_grid)**2 * np.sin(2*np.pi*t_grid/lambda_grid))) + 1.5

def P(lambda_grid, t_grid):
    return abs((2*np.pi/lambda_grid)**2 * np.sin(2*np.pi*t_grid/lambda_grid)) + abs((2*np.pi/lambda_grid)**2 * (1 / (1 + np.sin(2*np.pi*t_grid/lambda_grid)**2)))

def F(lambda_grid, t_grid):
    C_val = C(lambda_grid, t_grid)
    S_val = S(lambda_grid, t_grid)
    T_val = T(lambda_grid, t_grid)
    R_val = R(lambda_grid, t_grid)
    D_val = D(lambda_grid, t_grid)
    P_val = P(lambda_grid, t_grid)
    G_val = G(lambda_grid, t_grid)
    return 2 * G_val * (S_val + T_val - R_val) * D_val - P_val
#
# ================================================================
# 3. Evaluate fields
#
# ================================================================
t = np.linspace(0.0, 10.0, 600)
lam = np.linspace(0.5, 3.0, 600)
T_grid, lambda_grid = np.meshgrid(t, lam)

C_field = C(lambda_grid, T_grid)
L_field = L(lambda_grid, T_grid)
G_field = G(lambda_grid, T_grid)
A_field = A(lambda_grid, T_grid)

S_field = S(lambda_grid, T_grid)
T_field = T(lambda_grid, T_grid)
R_field = R(lambda_grid, T_grid)
D_field = D(lambda_grid, T_grid)
P_field = P(lambda_grid, T_grid)
F_field = F(lambda_grid, T_grid)
#
# ================================================================
# 4. Visualize figures
#
# ================================================================
fig, axes = plt.subplots(2, 3, figsize=(15, 8))
fig.suptitle('Operator Fields (600x600 grid)', fontsize=14)
ax = axes.flatten()
ax[0].imshow(S_field, extent=[0, 10, 0.5, 3.0], origin='lower', aspect='auto', cmap='viridis')
ax[0].set_title('Stability (S)')
ax[0].set_xlabel('t')
ax[0].set_ylabel('lambda')
ax[1].imshow(T_field, extent=[0, 10, 0.5, 3.0], origin='lower', aspect='auto', cmap='magma')
ax[1].set_title('Transition (T)')
ax[1].set_xlabel('t')
ax[1].set_ylabel('lambda')
ax[2].imshow(R_field, extent=[0, 10, 0.5, 3.0], origin='lower', aspect='auto', cmap='plasma')
ax[2].set_title('Resonance (R)')
ax[2].set_xlabel('t')
ax[2].set_ylabel('lambda')
ax[3].imshow(D_field, extent=[0, 10, 0.5, 3.0], origin='lower', aspect='auto', cmap='cividis')
ax[3].set_title('Divergence (D)')
ax[3].set_xlabel('t')
ax[3].set_ylabel('lambda')
ax[4].imshow(P_field, extent=[0, 10, 0.5, 3.0], origin='lower', aspect='auto', cmap='inferno')
ax[4].set_title('Phase-Lock (P)')
ax[4].set_xlabel('t')
ax[4].set_ylabel('lambda')
ax[5].imshow(F_field, extent=[0, 10, 0.5, 3.0], origin='lower', aspect='auto', cmap='RdBu')
ax[5].set_title('Combined Field (F)')
ax[5].set_xlabel('t')
ax[5].set_ylabel('lambda')
plt.tight_layout()
plt.savefig('operator_fields.png', dpi=150)
plt.show()
#
# ================================================================
# 5. Print min/max values
#
# ================================================================
print('=== Operator Fields (600x600 grid) ===')
print(f'Stability S: {np.min(S_field):.6f} -> {np.max(S_field):.6f}')
print(f'Transition T: {np.min(T_field):.6f} -> {np.max(T_field):.6f}')
print(f'Resonance R: {np.min(R_field):.6f} -> {np.max(R_field):.6f}')
print(f'Divergence D: {np.min(D_field):.6f} -> {np.max(D_field):.6f}')
print(f'Phase-Lock P: {np.min(P_field):.6f} -> {np.max(P_field):.6f}')
print(f'Combined F: {np.min(F_field):.6f} -> {np.max(F_field):.6f}')
#
# ================================================================
# 6. Numerical approximation
#
# ================================================================
print('\n=== Numerical Derivative Checks ===')
h = 0.001
t_test = 5.0
lam_test = 1.0
# Approximate derivative of C with central difference
dC_dt_approx = (C(lam_test, t_test + h) - C(lam_test, t_test - h)) / (2*h)
# Exact derivative of C
dC_dt_exact = (2*pi/lam_test) * cos(2*pi*t_test/lam_test)
print(f'C(t) derivative at t={t_test}, lambda={lam_test}:')
print(f'  Approx dC/dt: {dC_dt_approx:.6f}, Exact dC/dt: {dC_dt_exact:.6f}, Error: {abs(dC_dt_approx-dC_dt_exact):.6f}')
# Approximate derivative of L with central difference
dL_dt_approx = (L(lam_test, t_test + h) - L(lam_test, t_test - h)) / (2*h)
print(f'L(t) derivative at t={t_test}, lambda={lam_test}:')
print(f'  Approx dL/dt: {dL_dt_approx:.6f}')
print('Setup completed. Execution produced the static plots; not a dynamic simulation.')
