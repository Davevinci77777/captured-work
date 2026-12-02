import numpy as np, json, math, time, sys
from numba import njit

RADII = np.array([9.4, 14.1, 18.8, 23.5, 32.9, 51.7, 70.5])
NS = 36; NR = 7
# link ids: arcs r*36+s (252); radials 252+r*36+s r=0..5 (216); spokes 468+s (36)
NL = 504
def arc(r,s): return r*NS + (s % NS)
def rad(r,s): return 252 + r*NS + (s % NS)
def spoke(s): return 468 + (s % NS)

# plaquettes: list of (link_ids tuple, orientations tuple) in product order
plaq_links = []; plaq_ori = []; plaq_area = []
dth = 2*math.pi/NS
for r in range(NR-1):
    for s in range(NS):
        plaq_links.append([arc(r,s), rad(r,s+1), arc(r+1,s), rad(r,s)])
        plaq_ori.append([1, 1, -1, -1])
        plaq_area.append(0.5*dth*(RADII[r+1]**2 - RADII[r]**2))
for s in range(NS):
    plaq_links.append([spoke(s), arc(0,s), spoke(s+1)])
    plaq_ori.append([1, 1, -1])
    plaq_area.append(0.5*RADII[0]**2*math.sin(dth))
NP = len(plaq_links)
plaq_area = np.array(plaq_area)
# pad to 4 links (triangles get a dummy 4th factor = identity handled by nlinks)
PL = np.zeros((NP,4), dtype=np.int64); PO = np.zeros((NP,4), dtype=np.int64); PN = np.zeros(NP, dtype=np.int64)
for i,(ls,os_) in enumerate(zip(plaq_links, plaq_ori)):
    PN[i] = len(ls)
    for j,(l,o) in enumerate(zip(ls,os_)): PL[i,j] = l; PO[i,j] = o
# link -> plaquettes containing it (max 2), with position
link_plaq = [[] for _ in range(NL)]
for i in range(NP):
    for j in range(PN[i]): link_plaq[PL[i,j]].append((i,j))
LP = np.full((NL,2), -1, dtype=np.int64); LPOS = np.full((NL,2), -1, dtype=np.int64)
for l in range(NL):
    for k,(i,j) in enumerate(link_plaq[l]): LP[l,k] = i; LPOS[l,k] = j

@njit
def mm(A, B, out):
    for i in range(3):
        for j in range(3):
            s = 0j
            for k in range(3): s += A[i,k]*B[k,j]
            out[i,j] = s

@njit
def dagger(A, out):
    for i in range(3):
        for j in range(3): out[i,j] = np.conj(A[j,i])

@njit
def plaq_trace(U, PL, PO, PN, p, tmp1, tmp2, fac):
    # product in order
    M = np.empty((3,3), dtype=np.complex128)
    for i in range(3):
        for j in range(3): M[i,j] = 1.0+0j if i==j else 0j
    for j in range(PN[p]):
        l = PL[p,j]
        if PO[p,j] == 1:
            for i in range(3):
                for k in range(3): fac[i,k] = U[l,i,k]
        else:
            dagger(U[l], fac)
        mm(M, fac, tmp1)
        for i in range(3):
            for k in range(3): M[i,k] = tmp1[i,k]
    return M[0,0] + M[1,1] + M[2,2]

@njit
def xs_next(state):
    # xorshift64*
    x = state[0]
    x ^= x >> 12; x ^= (x << 25) & np.uint64(0xFFFFFFFFFFFFFFFF); x ^= x >> 27
    state[0] = x
    return (x * np.uint64(2685821657736338717)) >> np.uint64(11)

@njit
def uniform(state):
    return xs_next(state) * (1.0/9007199254740992.0)

@njit
def gauss(state):
    u1 = uniform(state); u2 = uniform(state)
    if u1 < 1e-300: u1 = 1e-300
    return math.sqrt(-2.0*math.log(u1)) * math.cos(2.0*math.pi*u2)

@njit
def proposal_R(state, eps, R):
    # R = R12 * R13 * R23, each an SU(2) subgroup rotation with angle ~ N(0,eps)
    for i in range(3):
        for j in range(3): R[i,j] = 1.0+0j if i==j else 0j
    pairs = np.empty((3,2), dtype=np.int64)
    pairs[0,0]=0; pairs[0,1]=1; pairs[1,0]=0; pairs[1,1]=2; pairs[2,0]=1; pairs[2,1]=2
    S = np.empty((3,3), dtype=np.complex128); T = np.empty((3,3), dtype=np.complex128)
    for q in range(3):
        i = pairs[q,0]; j = pairs[q,1]
        th = gauss(state)*eps
        ph = uniform(state)*2.0*math.pi; ps = uniform(state)*2.0*math.pi
        beta_c = math.sin(th/2.0)*complex(math.cos(ps), math.sin(ps))
        alpha = math.cos(th/2.0)*complex(math.cos(ph), math.sin(ph))
        for a in range(3):
            for b in range(3): S[a,b] = 1.0+0j if a==b else 0j
        S[i,i] = alpha; S[j,j] = np.conj(alpha); S[i,j] = beta_c; S[j,i] = -np.conj(beta_c)
        mm(S, R, T)
        for a in range(3):
            for b in range(3): R[a,b] = T[a,b]

@njit
def run_block(U, PL, PO, PN, LP, LPOS, weights, beta, eps, n_sweeps, measure_every,
              meas_plaq_w, meas_plaq_u, meas_rings, state):
    NLl = U.shape[0]; NPp = PL.shape[0]
    tmp1 = np.empty((3,3), dtype=np.complex128); tmp2 = np.empty((3,3), dtype=np.complex128)
    fac = np.empty((3,3), dtype=np.complex128); R = np.empty((3,3), dtype=np.complex128)
    Unew = np.empty((3,3), dtype=np.complex128); Uold = np.empty((3,3), dtype=np.complex128)
    acc = 0; att = 0; nm = 0
    for sweep in range(n_sweeps):
        for l in range(NLl):
            for i in range(3):
                for k in range(3): Uold[i,k] = U[l,i,k]
            proposal_R(state, eps, R)
            mm(R, Uold, Unew)
            dS = 0.0
            for kk in range(2):
                p = LP[l,kk]
                if p < 0: continue
                tro = plaq_trace(U, PL, PO, PN, p, tmp1, tmp2, fac)
                for i in range(3):
                    for k in range(3): U[l,i,k] = Unew[i,k]
                trn = plaq_trace(U, PL, PO, PN, p, tmp1, tmp2, fac)
                for i in range(3):
                    for k in range(3): U[l,i,k] = Uold[i,k]
                dS += -beta*weights[p]*(trn.real - tro.real)/3.0
            att += 1
            if dS <= 0.0 or uniform(state) < math.exp(-dS):
                for i in range(3):
                    for k in range(3): U[l,i,k] = Unew[i,k]
                acc += 1
        if measure_every > 0 and (sweep+1) % measure_every == 0:
            sw = 0.0; su = 0.0; wsum = 0.0
            for p in range(NPp):
                tr = plaq_trace(U, PL, PO, PN, p, tmp1, tmp2, fac)
                v = 1.0 - tr.real/3.0
                sw += weights[p]*v; wsum += weights[p]; su += v
            meas_plaq_w[nm] = sw/wsum; meas_plaq_u[nm] = su/NPp
            for r in range(7):
                M = np.empty((3,3), dtype=np.complex128)
                for i in range(3):
                    for k in range(3): M[i,k] = 1.0+0j if i==k else 0j
                for s in range(36):
                    mm(M, U[r*36+s], tmp1)
                    for i in range(3):
                        for k in range(3): M[i,k] = tmp1[i,k]
                meas_rings[nm, r] = (M[0,0]+M[1,1]+M[2,2])/3.0
            nm += 1
    return acc, att, nm

def haar_su3(rng):
    z = (rng.standard_normal((3,3)) + 1j*rng.standard_normal((3,3)))/math.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diag(r); ph = d/np.abs(d)
    q = q @ np.diag(ph.conj())
    det = np.linalg.det(q); q[:,0] *= det.conj()
    return q

def jackknife(x):
    x = np.asarray(x); n = len(x); m = x.mean()
    jk = np.array([np.delete(x,i).mean() for i in range(n)])
    return float(m), float(math.sqrt((n-1)*np.sum((jk-m)**2)))

def lag1(x):
    x = np.asarray(x, dtype=float); x = x - x.mean()
    d = np.sum(x*x)
    return float(np.sum(x[:-1]*x[1:])/d) if d > 0 else 0.0

def run_model(name, weights, seed=20261202):
    rng = np.random.default_rng(seed)
    results = {}
    for beta in [0.0, 1.0, 2.0, 4.0, 6.0, 10.0]:
        U = np.array([haar_su3(rng) for _ in range(NL)])
        state = np.array([np.uint64(seed*2654435761 + int(beta*10) + 1)], dtype=np.uint64)
        eps = 0.6
        dummy_w = np.zeros(1); dummy_u = np.zeros(1); dummy_r = np.zeros((1,7), dtype=complex)
        # thermalization with eps adaptation every 50 sweeps
        for blk in range(10):
            acc, att, _ = run_block(U, PL, PO, PN, LP, LPOS, weights, beta, eps, 50, 0, dummy_w, dummy_u, dummy_r, state)
            rate = acc/att
            if beta > 0:
                if rate > 0.6: eps *= 1.15
                elif rate < 0.4: eps /= 1.15
        mw = np.zeros(200); mu = np.zeros(200); mr = np.zeros((200,7), dtype=complex)
        acc, att, nm = run_block(U, PL, PO, PN, LP, LPOS, weights, beta, eps, 2000, 10, mw, mu, mr, state)
        rings = []
        for r in range(7):
            mr_r = mr[:,r]
            rings.append({'ring': r, 'radius_m': float(RADII[r]), 'enclosed_area_m2': float(math.pi*RADII[r]**2),
                          'W_mean_real': float(mr_r.real.mean()), 'W_mean_imag': float(mr_r.imag.mean()),
                          'W_abs_mean': float(np.abs(mr_r).mean()),
                          'minus_ln_abs_meanW': float(-math.log(abs(mr_r.mean()))) if abs(mr_r.mean())>0 else None})
        pw_m, pw_e = jackknife(mw); pu_m, pu_e = jackknife(mu)
        results[str(beta)] = {
            'beta': beta, 'eps_frozen': float(eps), 'acceptance_measurement': float(acc/att),
            'n_configs': int(nm),
            'plaquette_weighted_mean': pw_m, 'plaquette_weighted_jackknife_se': pw_e,
            'plaquette_unweighted_mean': pu_m, 'plaquette_unweighted_jackknife_se': pu_e,
            'plaquette_lag1_autocorr': lag1(mw),
            'raw_plaquette_weighted': [float(x) for x in mw],
            'raw_plaquette_unweighted': [float(x) for x in mu],
            'raw_rings_Tr_over_3': [[[float(z.real), float(z.imag)] for z in mr[i]] for i in range(nm)],
            'rings': rings}
        print(f"[{name}] beta={beta} eps={eps:.3f} acc={acc/att:.3f} plaq_w={pw_m:.5f}+/-{pw_e:.5f} plaq_u={pu_m:.5f}+/-{pu_e:.5f} lag1={lag1(mw):.3f}", flush=True)
    return results

if __name__ == '__main__':
    t0 = time.time()
    wA = plaq_area/plaq_area.mean()
    inv = 1.0/plaq_area; wB = inv/inv.mean()
    print(f"plaquettes={NP} links={NL} mean wA={wA.mean():.6f} mean wB={wB.mean():.6f}", flush=True)
    print(f"python={sys.version.split()[0]} numpy={np.__version__}", flush=True)
    import numba; print(f"numba={numba.__version__}", flush=True)
    out = {'geometry': 'Graph-R (001C): 36 even spokes (synthetic, labeled), measured unit-ladder radii',
           'radii_m': [float(x) for x in RADII], 'n_links': NL, 'n_plaquettes': NP,
           'plaquette_areas_m2': [float(x) for x in plaq_area],
           'seed': 20261202, 'hot_start': True, 'thermalization_sweeps': 500,
           'measurement_every': 10, 'configs_per_beta': 200,
           'eps_policy': 'adapted during thermalization to ~0.5 acceptance, frozen for measurement',
           'model_A_area_weighting': run_model('A', wA),
           'model_B_inverse_area_weighting': run_model('B', wB)}
    out['wall_seconds'] = time.time()-t0
    json.dump(out, open('ym_geometry_001d_output.json','w'), indent=1)
    print(f"DONE wall={out['wall_seconds']:.1f}s", flush=True)
