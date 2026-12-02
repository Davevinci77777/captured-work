import numpy as np, json, math
rng = np.random.default_rng(20261202)
RADII = [9.4, 14.1, 18.8, 23.5, 32.9, 51.7, 70.5]
NS = 36; NR = len(RADII)

def haar_su3(rng):
    z = (rng.standard_normal((3,3)) + 1j*rng.standard_normal((3,3)))/math.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diag(r); ph = d/np.abs(d)
    q = q @ np.diag(ph.conj())
    det = np.linalg.det(q)
    q[:, 0] *= det.conj()  # force det=1
    return q

# edges: ring arcs (r,s)->(r,s+1); radial (r,s)->(r+1,s); center->(0,s)
def build_links(mode):
    L = {}
    def U():
        return np.eye(3, dtype=complex) if mode=='identity' else haar_su3(rng)
    for r in range(NR):
        for s in range(NS): L[((r,s),(r,(s+1)%NS))] = U()
    for r in range(NR-1):
        for s in range(NS): L[((r,s),(r+1,s))] = U()
    for s in range(NS): L[(('c',),(0,s))] = U()
    return L

def get(L, a, b):
    if (a,b) in L: return L[(a,b)]
    return L[(b,a)].conj().T

def plaquettes():
    P = []
    for r in range(NR-1):
        for s in range(NS):
            P.append([(r,s),(r,(s+1)%NS),(r+1,(s+1)%NS),(r+1,s)])
    for s in range(NS):
        P.append([('c',),(0,s),(0,(s+1)%NS)])
    return P

def loop_trace(L, path):
    M = np.eye(3, dtype=complex)
    for a, b in zip(path, path[1:] + path[:1]): M = M @ get(L, a, b)
    return np.trace(M)

P = plaquettes()
out = {}
# 1. identity
Lid = build_links('identity')
tr_id = [loop_trace(Lid, p) for p in P]
out['identity_plaquette_trace_max_dev_from_3'] = float(max(abs(t-3) for t in tr_id))
# 2. random
L = build_links('random')
unit_res = max(float(np.max(np.abs(u.conj().T@u - np.eye(3)))) for u in L.values())
det_res = max(float(abs(np.linalg.det(u)-1)) for u in L.values())
out['unitarity_residual_max'] = unit_res
out['det_residual_max'] = det_res
tr = [loop_trace(L, p) for p in P]
out['random_plaquette_Tr_over_3'] = {'mean_real': float(np.mean([t.real/3 for t in tr])), 'min_real': float(min(t.real/3 for t in tr)), 'max_real': float(max(t.real/3 for t in tr))}
# 4. gauge invariance
verts = [('c',)] + [(r,s) for r in range(NR) for s in range(NS)]
G = {v: haar_su3(rng) for v in verts}
Lg = {(a,b): G[a] @ u @ G[b].conj().T for (a,b), u in L.items()}
tr_g = [loop_trace(Lg, p) for p in P]
out['gauge_invariance_max_trace_dev'] = float(max(abs(a-b) for a,b in zip(tr, tr_g)))
# 5. ring Wilson loops with dimensions
rings = []
for r in range(NR):
    path = [(r,s) for s in range(NS)]
    t = loop_trace(L, path)
    rings.append({'ring': r, 'radius_m': RADII[r], 'circumference_m': round(2*math.pi*RADII[r],2),
                  'enclosed_area_m2': round(math.pi*RADII[r]**2,1), 'Tr_over_3_real': float(t.real/3), 'Tr_over_3_imag': float(t.imag/3)})
out['ring_wilson_loops'] = rings
out['geometry_note'] = 'Graph-R test geometry: measured radii, spokes regularized to even 10 deg (invented, labeled). Not a monument claim.'
print(json.dumps(out, indent=1))
json.dump(out, open('ym_geometry_001c_output.json','w'), indent=1)
