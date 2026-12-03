import numpy as np, json, math, time, sys, os
from numba import njit

@njit
def xs_next(state):
    x = state[0]
    x ^= x >> 12; x ^= (x << 25) & np.uint64(0xFFFFFFFFFFFFFFFF); x ^= x >> 27
    state[0] = x
    return (x * np.uint64(2685821657736338717)) >> np.uint64(11)
@njit
def uniform(state): return xs_next(state) * (1.0/9007199254740992.0)
@njit
def gauss(state):
    u1 = uniform(state); u2 = uniform(state)
    if u1 < 1e-300: u1 = 1e-300
    return math.sqrt(-2.0*math.log(u1)) * math.cos(2.0*math.pi*u2)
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
def proposal_R(state, eps, R):
    # R = exp(i*eps*H), H = sum a_k lambda_k (Gell-Mann), a_k ~ N(0,1).
    # H law symmetric under H -> -H, so rho(R) = rho(R-dagger) exactly (analytic).
    # Series to 3rd order + Gram-Schmidt reunitarization with det fix.
    a = np.empty(8)
    for k in range(8): a[k] = gauss(state)
    H = np.empty((3,3), dtype=np.complex128)
    # lambda1..8 components
    H[0,0] = a[2]/math.sqrt(3.0) + a[7]/math.sqrt(3.0)
    H[1,1] = -a[2]/math.sqrt(3.0) + a[7]/math.sqrt(3.0)
    H[2,2] = -2.0*a[7]/math.sqrt(3.0)
    H[0,1] = complex(a[0], -a[1]); H[1,0] = complex(a[0], a[1])
    H[0,2] = complex(a[3], -a[4]); H[2,0] = complex(a[3], a[4])
    H[1,2] = complex(a[5], -a[6]); H[2,1] = complex(a[5], a[6])
    # normalize H: ||H||_F = sqrt(2 * sum a^2); scale so eps is the step size
    nrm = 0.0
    for k in range(8): nrm += a[k]*a[k]
    sc = eps / math.sqrt(2.0*nrm) if nrm > 0 else 0.0
    H2 = np.empty((3,3), dtype=np.complex128); H3 = np.empty((3,3), dtype=np.complex128)
    mm(H, H, H2); mm(H2, H, H3)
    for i in range(3):
        for j in range(3):
            R[i,j] = (1.0+0j if i==j else 0j) + 1j*sc*H[i,j] - 0.5*sc*sc*H2[i,j] - (1j/6.0)*sc**3*H3[i,j]
    # Gram-Schmidt on columns
    for c in range(3):
        for pc in range(c):
            dot = 0j
            for i in range(3): dot += np.conj(R[i,pc])*R[i,c]
            for i in range(3): R[i,c] -= dot*R[i,pc]
        n2 = 0.0
        for i in range(3): n2 += (R[i,c]*np.conj(R[i,c])).real
        n2 = math.sqrt(n2)
        for i in range(3): R[i,c] /= n2
    # det fix: multiply first column by conj(det)
    det = (R[0,0]*(R[1,1]*R[2,2]-R[1,2]*R[2,1]) - R[0,1]*(R[1,0]*R[2,2]-R[1,2]*R[2,0])
           + R[0,2]*(R[1,0]*R[2,1]-R[1,1]*R[2,0]))
    ph = np.conj(det)/abs(det)
    for i in range(3): R[i,0] *= ph
@njit
def staple(U, plus, minus, mu, s, S, t1, t2, t3):
    for i in range(3):
        for j in range(3): S[i,j] = 0j
    smu = plus[mu, s]
    for nu in range(4):
        if nu == mu: continue
        snu = plus[nu, s]
        dagger(U[mu, snu], t1); mm(U[nu, smu], t1, t2); dagger(U[nu, s], t1); mm(t2, t1, t3)
        for i in range(3):
            for j in range(3): S[i,j] += t3[i,j]
        smn = minus[nu, s]; smumn = plus[mu, smn]
        dagger(U[nu, smumn], t1); dagger(U[mu, smn], t2); mm(t1, t2, t3); mm(t3, U[nu, smn], t1)
        for i in range(3):
            for j in range(3): S[i,j] += t1[i,j]
@njit
def sweep(U, plus, minus, beta, eps, state):
    NS = U.shape[1]
    S = np.empty((3,3), dtype=np.complex128); t1 = np.empty((3,3), dtype=np.complex128)
    t2 = np.empty((3,3), dtype=np.complex128); t3 = np.empty((3,3), dtype=np.complex128)
    R = np.empty((3,3), dtype=np.complex128); Un = np.empty((3,3), dtype=np.complex128)
    acc = 0; att = 0
    for mu in range(4):
        for s in range(NS):
            staple(U, plus, minus, mu, s, S, t1, t2, t3)
            proposal_R(state, eps, R); mm(R, U[mu, s], Un)
            mm(Un, S, t1); mm(U[mu, s], S, t2)
            dS = -beta/3.0 * ((t1[0,0]+t1[1,1]+t1[2,2]).real - (t2[0,0]+t2[1,1]+t2[2,2]).real)
            att += 1
            if dS <= 0.0 or uniform(state) < math.exp(-dS):
                for i in range(3):
                    for j in range(3): U[mu, s, i, j] = Un[i, j]
                acc += 1
    return acc, att
@njit
def wilson_loops(U, plus, minus, out):
    NS = U.shape[1]
    M = np.empty((3,3), dtype=np.complex128); t1 = np.empty((3,3), dtype=np.complex128)
    fac = np.empty((3,3), dtype=np.complex128)
    for a in range(4):
        for b in range(4): out[a,b] = 0.0
    npl = 0
    for mu in range(4):
        for nu in range(mu+1, 4):
            npl += 1
            for s in range(NS):
                for R_ in range(1, 5):
                    for T_ in range(1, 5):
                        for i in range(3):
                            for j in range(3): M[i,j] = 1.0+0j if i==j else 0j
                        x = s
                        for a in range(R_):
                            mm(M, U[mu, x], t1)
                            for i in range(3):
                                for j in range(3): M[i,j] = t1[i,j]
                            x = plus[mu, x]
                        for a in range(T_):
                            mm(M, U[nu, x], t1)
                            for i in range(3):
                                for j in range(3): M[i,j] = t1[i,j]
                            x = plus[nu, x]
                        for a in range(R_):
                            xm = minus[mu, x]; dagger(U[mu, xm], fac); mm(M, fac, t1)
                            for i in range(3):
                                for j in range(3): M[i,j] = t1[i,j]
                            x = xm
                        for a in range(T_):
                            xm = minus[nu, x]; dagger(U[nu, xm], fac); mm(M, fac, t1)
                            for i in range(3):
                                for j in range(3): M[i,j] = t1[i,j]
                            x = xm
                        out[R_-1, T_-1] += (M[0,0]+M[1,1]+M[2,2]).real/3.0
    for a in range(4):
        for b in range(4): out[a,b] /= (NS * npl)
    return out

def build_tables(L):
    NS = L**4
    plus = np.zeros((4, NS), dtype=np.int64); minus = np.zeros((4, NS), dtype=np.int64)
    def idx(x): return ((x[0]*L + x[1])*L + x[2])*L + x[3]
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    x = [x0,x1,x2,x3]; s = idx(x)
                    for mu in range(4):
                        xp = list(x); xp[mu] = (xp[mu]+1) % L; plus[mu, s] = idx(xp)
                        xm = list(x); xm[mu] = (xm[mu]-1) % L; minus[mu, s] = idx(xm)
    return plus, minus

def haar_su3(rng):
    z = (rng.standard_normal((3,3)) + 1j*rng.standard_normal((3,3)))/math.sqrt(2)
    q, r = np.linalg.qr(z); d = np.diag(r); ph = d/np.abs(d)
    q = q @ np.diag(ph.conj()); det = np.linalg.det(q); q[:,0] *= det.conj()
    return q

def jackknife(x):
    x = np.asarray(x); n = len(x); m = x.mean()
    jk = np.array([np.delete(x,i).mean() for i in range(n)])
    return float(m), float(math.sqrt((n-1)*np.sum((jk-m)**2)))

def run_one(L, beta, seed=20261202, therm=500, nmeas_sweeps=2000, meas_every=10, ckpt_dir=None):
    plus, minus = build_tables(L)
    NS = L**4
    rng = np.random.default_rng(seed + L*100 + int(beta*10))
    U = np.array([[haar_su3(rng) for _ in range(NS)] for _ in range(4)])
    state = np.array([np.uint64(seed*2654435761 + L*97 + int(beta*10) + 1)], dtype=np.uint64)
    eps = 0.6
    for blk in range(therm//10):
        acc = att = 0
        for _ in range(10):
            a, t = sweep(U, plus, minus, beta, eps, state); acc += a; att += t
        rate = acc/att
        if beta > 0 and rate > 0:
            eps *= min(2.0, max(0.4, math.sqrt(rate/0.5)))
    ncfg = nmeas_sweeps//meas_every
    loops = np.zeros((ncfg, 4, 4)); plaq = np.zeros(ncfg)
    out = np.zeros((4,4))
    acc = att = 0; nm = 0
    for sw in range(nmeas_sweeps):
        a, t = sweep(U, plus, minus, beta, eps, state); acc += a; att += t
        if (sw+1) % meas_every == 0:
            wilson_loops(U, plus, minus, out)
            loops[nm] = out; plaq[nm] = 1.0 - out[0,0]; nm += 1
    res = {'L': L, 'beta': beta, 'eps_frozen': float(eps), 'acceptance': float(acc/att),
           'n_configs': int(nm), 'plaquette_1minusReTr3_mean': float(plaq.mean()),
           'W_mean': [[float(loops[:,a,b].mean()) for b in range(4)] for a in range(4)],
           'W_jackknife_se': [[jackknife(loops[:,a,b])[1] for b in range(4)] for a in range(4)],
           'raw_W': [[[float(loops[n,a,b]) for b in range(4)] for a in range(4)] for n in range(nm)]}
    if ckpt_dir:
        np.save(os.path.join(ckpt_dir, f'config_L{L}_b{beta}.npy'), U)
    return res

def atomic_dump(obj, path):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)

def checkpoint_valid(ckpt, L, beta):
    p = os.path.join(ckpt, f'config_L{L}_b{beta}.npy')
    if not os.path.exists(p):
        return False
    try:
        arr = np.load(p)
        return arr.shape == (4, L**4, 3, 3)
    except Exception:
        return False

if __name__ == '__main__':
    import fcntl
    ckpt = os.path.expanduser('~/workspace/ym-sim/longrun_stage1')
    os.makedirs(ckpt, exist_ok=True)
    lockf = open(os.path.join(ckpt, 'runner.lock'), 'a+')
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print('another Stage 1 runner holds the lock; exiting (single-worker enforcement)', flush=True)
        sys.exit(0)
    outfile = os.path.join(ckpt, 'stage1_results.json')
    results = {}
    if os.path.exists(outfile):
        results = json.load(open(outfile))
    jobs = [(8, 5.7), (8, 6.0), (8, 6.2), (12, 5.7), (12, 6.0), (12, 6.2)]
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        jobs = [(4, 6.0)]
    for (L, beta) in jobs:
        key = f'L{L}_b{beta}'
        if key in results:
            if checkpoint_valid(ckpt, L, beta):
                print(f'skip {key} (checkpointed + validated)', flush=True); continue
            print(f'WARNING {key}: result present but checkpoint missing/invalid; re-running', flush=True)
            del results[key]
        t0 = time.time()
        r = run_one(L, beta, ckpt_dir=ckpt)
        r['wall_seconds'] = time.time()-t0
        results[key] = r
        atomic_dump(results, outfile)
        print(f"{key}: plaq(1-ReTr/3)={r['plaquette_1minusReTr3_mean']:.4f} acc={r['acceptance']:.3f} wall={r['wall_seconds']:.0f}s", flush=True)
    print('STAGE1 DONE', flush=True)
