import numpy as np, json, math, time, sys
from numba import njit
import ym_geometry_001d_run as M

# sector loop classes
classes = []
for i in range(6):
    for k in range(1,5): classes.append((i, i+1, k))
for i in range(5):
    for k in range(1,4): classes.append((i, i+2, k))
for i in range(4):
    for k in range(1,3): classes.append((i, i+3, k))
NC = len(classes)
dth = 2*math.pi/36
class_area = np.array([0.5*k*dth*(M.RADII[j]**2 - M.RADII[i]**2) for (i,j,k) in classes])
class_links = np.array([2*(j-i)+2*k for (i,j,k) in classes])

# build loop paths: for each class, for each start s: list of (link_id, orientation)
# path: radial out at s from i to j (fwd), arc on ring j from s to s+k (fwd), radial back at s+k from j to i (bwd), arc on ring i from s+k to s (bwd)
maxlen = 16
LPATH = np.zeros((NC, 36, maxlen), dtype=np.int64)
LORI = np.zeros((NC, 36, maxlen), dtype=np.int64)
LLEN = np.zeros((NC, 36), dtype=np.int64)
for ci,(i,j,k) in enumerate(classes):
    for s in range(36):
        seq = []
        for r in range(i, j): seq.append((M.rad(r,s), 1))
        for t in range(k): seq.append((M.arc(j, s+t), 1))
        for r in range(j-1, i-1, -1): seq.append((M.rad(r, s+k), -1))
        for t in range(k-1, -1, -1): seq.append((M.arc(i, s+t), -1))
        LLEN[ci,s] = len(seq)
        for q,(l,o) in enumerate(seq): LPATH[ci,s,q] = l; LORI[ci,s,q] = o

@njit
def measure_sectors(U, LPATH, LORI, LLEN, NC, out):
    tmp = np.empty((3,3), dtype=np.complex128); fac = np.empty((3,3), dtype=np.complex128)
    Mx = np.empty((3,3), dtype=np.complex128)
    for ci in range(NC):
        tot = 0.0
        for s in range(36):
            for a in range(3):
                for b in range(3): Mx[a,b] = 1.0+0j if a==b else 0j
            for q in range(LLEN[ci,s]):
                l = LPATH[ci,s,q]
                if LORI[ci,s,q] == 1:
                    for a in range(3):
                        for b in range(3): fac[a,b] = U[l,a,b]
                else:
                    M.dagger(U[l], fac)
                M.mm(Mx, fac, tmp)
                for a in range(3):
                    for b in range(3): Mx[a,b] = tmp[a,b]
            tot += (Mx[0,0]+Mx[1,1]+Mx[2,2]).real/3.0
        out[ci] = tot/36.0

@njit
def run_block_e(U, PL, PO, PN, LP, LPOS, weights, beta, eps, n_sweeps, measure_every,
                LPATH, LORI, LLEN, NC, meas_sec, meas_plaq_w, meas_plaq_u, state):
    # reuse 001D sweep logic by copying: simpler to call M.run_block for sweeps without measurement,
    # but measurement must interleave; implement here via same primitives
    NLl = U.shape[0]; NPp = PL.shape[0]
    tmp1 = np.empty((3,3), dtype=np.complex128); tmp2 = np.empty((3,3), dtype=np.complex128)
    fac = np.empty((3,3), dtype=np.complex128); R = np.empty((3,3), dtype=np.complex128)
    Unew = np.empty((3,3), dtype=np.complex128); Uold = np.empty((3,3), dtype=np.complex128)
    sec = np.empty(NC)
    acc = 0; att = 0; nm = 0
    for sweep in range(n_sweeps):
        for l in range(NLl):
            for i in range(3):
                for k2 in range(3): Uold[i,k2] = U[l,i,k2]
            M.proposal_R(state, eps, R); M.mm(R, Uold, Unew)
            dS = 0.0
            for kk in range(2):
                p = LP[l,kk]
                if p < 0: continue
                tro = M.plaq_trace(U, PL, PO, PN, p, tmp1, tmp2, fac)
                for i in range(3):
                    for k2 in range(3): U[l,i,k2] = Unew[i,k2]
                trn = M.plaq_trace(U, PL, PO, PN, p, tmp1, tmp2, fac)
                for i in range(3):
                    for k2 in range(3): U[l,i,k2] = Uold[i,k2]
                dS += -beta*weights[p]*(trn.real - tro.real)/3.0
            att += 1
            if dS <= 0.0 or M.uniform(state) < math.exp(-dS):
                for i in range(3):
                    for k2 in range(3): U[l,i,k2] = Unew[i,k2]
                acc += 1
        if measure_every > 0 and (sweep+1) % measure_every == 0:
            measure_sectors(U, LPATH, LORI, LLEN, NC, sec)
            for ci in range(NC): meas_sec[nm, ci] = sec[ci]
            sw = 0.0; su = 0.0; wsum = 0.0
            for p in range(NPp):
                tr = M.plaq_trace(U, PL, PO, PN, p, tmp1, tmp2, fac)
                v = 1.0 - tr.real/3.0; sw += weights[p]*v; wsum += weights[p]; su += v
            meas_plaq_w[nm] = sw/wsum; meas_plaq_u[nm] = su/NPp
            nm += 1
    return acc, att, nm

def jackknife(x):
    x = np.asarray(x); n = len(x); m = x.mean()
    jk = np.array([np.delete(x,i).mean() for i in range(n)])
    return float(m), float(math.sqrt((n-1)*np.sum((jk-m)**2)))

def run_model(name, weights, seed=20261202):
    rng = np.random.default_rng(seed); results = {}
    for beta in [2.0, 4.0, 6.0, 10.0]:
        U = np.array([M.haar_su3(rng) for _ in range(M.NL)])
        state = np.array([np.uint64(seed*2654435761 + int(beta*10) + 1)], dtype=np.uint64)
        eps = 0.6
        dsec = np.zeros((1,NC)); dw = np.zeros(1); du = np.zeros(1)
        for blk in range(10):
            acc, att, _ = run_block_e(U, M.PL, M.PO, M.PN, M.LP, M.LPOS, weights, beta, eps, 50, 0,
                                      LPATH, LORI, LLEN, NC, dsec, dw, du, state)
            rate = acc/att
            if rate > 0.6: eps *= 1.15
            elif rate < 0.4: eps /= 1.15
        msec = np.zeros((200, NC)); mw = np.zeros(200); mu = np.zeros(200)
        acc, att, nm = run_block_e(U, M.PL, M.PO, M.PN, M.LP, M.LPOS, weights, beta, eps, 2000, 10,
                                   LPATH, LORI, LLEN, NC, msec, mw, mu, state)
        cls = []
        for ci,(i,j,k) in enumerate(classes):
            m_, e_ = jackknife(msec[:,ci])
            cls.append({'i': i, 'j': j, 'k': k, 'n_links': int(class_links[ci]), 'area_m2': float(class_area[ci]),
                        'W_mean': m_, 'W_jackknife_se': e_})
        # area-law fit on classes with W > 0.05
        pts = [(c['area_m2'], -math.log(c['W_mean'])) for c in cls if c['W_mean'] > 0.05]
        fit = None
        if len(pts) >= 3:
            xs = np.array([p[0] for p in pts]); ys = np.array([p[1] for p in pts])
            A = np.vstack([xs, np.ones_like(xs)]).T
            coef, *_ = np.linalg.lstsq(A, ys, rcond=None)
            fit = {'slope_per_m2': float(coef[0]), 'intercept': float(coef[1]), 'n_points': len(pts)}
        pw_m, pw_e = jackknife(mw)
        results[str(beta)] = {'beta': beta, 'eps_frozen': float(eps), 'acceptance': float(acc/att),
                              'plaquette_weighted_mean': pw_m, 'plaquette_weighted_se': pw_e,
                              'sector_classes': cls, 'area_law_fit': fit,
                              'raw_sector_W': [[float(x) for x in msec[n]] for n in range(nm)]}
        print(f"[{name}] beta={beta} plaq_w={pw_m:.4f} fit={fit}", flush=True)
    return results

if __name__ == '__main__':
    t0 = time.time()
    wA = M.plaq_area/M.plaq_area.mean(); inv = 1.0/M.plaq_area; wB = inv/inv.mean()
    print(f"sector classes={NC}", flush=True)
    out = {'seed': 20261202, 'classes': [{'i': i, 'j': j, 'k': k} for (i,j,k) in classes],
           'model_A_area_weighting': run_model('A', wA),
           'model_B_inverse_area_weighting': run_model('B', wB)}
    out['wall_seconds'] = time.time()-t0
    json.dump(out, open('ym_geometry_001e_output.json','w'), indent=1)
    print(f"DONE wall={out['wall_seconds']:.1f}s", flush=True)
