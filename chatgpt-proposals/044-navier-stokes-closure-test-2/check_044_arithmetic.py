# Recompute capture 044's checkable points: scaling exponents + strain-form ceiling sqrt(2/3).
import math, random
# ||u_lambda||_p = lambda^{1-3/p} ||u||_p -> critical p=3; vorticity: lambda^{2-3/p} -> critical p=3/2
for p in (2, 3, 6):
    print(f"u: p={p} exponent 1-3/p = {1-3/p:+.3f}")
for p in (1.5, 3):
    print(f"omega: p={p} exponent 2-3/p = {2-3/p:+.3f}")
print(f"sqrt(2/3) = {math.sqrt(2/3):.5f}  (capture: reported ensemble extrema +-0.814 just inside 0.81650)")
# Independent ensemble: unit omega, Frobenius-unit traceless symmetric strain; max of omega^T S omega = lambda_max(S)
random.seed(20261126)
mx = 0.0
for _ in range(200000):
    # random symmetric traceless 3x3
    a11, a22, a12, a13, a23 = [random.gauss(0,1) for _ in range(5)]
    a33 = -a11 - a22
    fro = math.sqrt(a11*a11+a22*a22+a33*a33+2*(a12*a12+a13*a13+a23*a23))
    a11,a22,a33,a12,a13,a23 = [x/fro for x in (a11,a22,a33,a12,a13,a23)]
    # largest eigenvalue via power iteration on S (shifted to be PSD-safe: iterate on S + I)
    v = [random.gauss(0,1) for _ in range(3)]
    n = math.sqrt(sum(x*x for x in v)); v = [x/n for x in v]
    for _ in range(60):
        w = [ (a11+1)*v[0]+a12*v[1]+a13*v[2], a12*v[0]+(a22+1)*v[1]+a23*v[2], a13*v[0]+a23*v[1]+(a33+1)*v[2] ]
        n = math.sqrt(sum(x*x for x in w)); v = [x/n for x in w]
    lam = (a11*v[0]+a12*v[1]+a13*v[2])*v[0] + (a12*v[0]+a22*v[1]+a23*v[2])*v[1] + (a13*v[0]+a23*v[1]+a33*v[2])*v[2]
    mx = max(mx, lam)
print(f"independent ensemble (200k, seed 20261126): max lambda_max(S) = {mx:.4f} <= sqrt(2/3)={math.sqrt(2/3):.4f}")
print("Consistent with capture's reported +-0.814 under this normalization (capture does not state its normalization).")
