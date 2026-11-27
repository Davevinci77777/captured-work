# Independent recompute of capture 123's verification points (IFG-004R6; title says gravity waves — no GW content).
import math
from math import gcd
def primitives_disk(K):
    pts = []
    for p in range(-K, K+1):
        for q in range(-K, K+1):
            if (p, q) == (0, 0): continue
            if p*p + q*q > K*K: continue
            if gcd(abs(p), abs(q)) != 1: continue
            pts.append((p, q))
    return pts
pts4 = primitives_disk(4)
print(f"primitive points in K=4 disk (sign-distinct): {len(pts4)}  (capture: 32; Ex.1 formula 4*sum phi = 24)")
fq_strict = [p for p in pts4 if p[0] > 0 and p[1] > 0]
fq_axes = [p for p in pts4 if p[0] >= 0 and p[1] >= 0]
print(f"first quadrant strict: {len(fq_strict)} (capture: 7); incl axes: {len(fq_axes)} (capture: 9); Ex.3 claims 6 = sum phi(1..4)")
def det_scan(K):
    pts = primitives_disk(K)
    pts.sort(key=lambda p: math.atan2(p[1], p[0]))
    bad = 0
    n = len(pts)
    for i in range(n):
        p, q = pts[i], pts[(i+1) % n]
        if abs(p[0]*q[1] - p[1]*q[0]) != 1: bad += 1
    return bad
for K in (4, 5, 8, 12, 20, 40):
    print(f"K={K}: adjacent pairs with |det| != 1: {det_scan(K)}  (capture: 0 at each K)")
m = (math.sqrt(5)-1)/2
d4 = abs(math.atan(m) - math.atan(2/3))
print(f"delta_4 = {d4:.11f}  (capture computed 0.03442824465; pasted ledgers print 0.03442841)")
E, h, d = 8.688215e-04, 0.0125, 0.03442841
print(f"E/(h d) = {E/(h*d):.4f}; E/(h d^2) = {E/(h*d*d):.3f}; E/(h d)^2 [E over (h*d)^2] = {E/(h*d)**2:.2f} — none = 4673.8912 (capture agrees)")
print(f"asymptotic N_K = (6/pi)K^2 density check at K=40: counted {len(primitives_disk(40))}, (6/pi)*1600 = {6/math.pi*1600:.1f}")
