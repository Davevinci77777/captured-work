import numpy as np, math, json, time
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
def proposal_R(state, eps, R):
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
def test1(eps, N, seed):
    state = np.array([np.uint64(seed)], dtype=np.uint64)
    R = np.empty((3,3), dtype=np.complex128); Rd = np.empty((3,3), dtype=np.complex128)
    T1 = np.empty((3,3), dtype=np.complex128); T2 = np.empty((3,3), dtype=np.complex128)
    # accumulators: 18 entry components + Tr, Tr2, Tr3 (re,im each) = 24 functions; sums for R and R-dagger, sums of squares
    sR = np.zeros(24); sD = np.zeros(24); qR = np.zeros(24); qD = np.zeros(24)
    for n in range(N):
        proposal_R(state, eps, R)
        for i in range(3):
            for j in range(3): Rd[i,j] = np.conj(R[j,i])
        mm(R, R, T1); mm(T1, R, T2)
        tr1 = R[0,0]+R[1,1]+R[2,2]; tr2 = T1[0,0]+T1[1,1]+T1[2,2]; tr3 = T2[0,0]+T2[1,1]+T2[2,2]
        mm(Rd, Rd, T1); mm(T1, Rd, T2)
        td1 = Rd[0,0]+Rd[1,1]+Rd[2,2]; td2 = T1[0,0]+T1[1,1]+T1[2,2]; td3 = T2[0,0]+T2[1,1]+T2[2,2]
        idx = 0
        for i in range(3):
            for j in range(3):
                sR[idx] += R[i,j].real; qR[idx] += R[i,j].real**2
                sD[idx] += Rd[i,j].real; qD[idx] += Rd[i,j].real**2; idx += 1
                sR[idx] += R[i,j].imag; qR[idx] += R[i,j].imag**2
                sD[idx] += Rd[i,j].imag; qD[idx] += Rd[i,j].imag**2; idx += 1
        for val, vald in ((tr1,td1),(tr2,td2),(tr3,td3)):
            sR[idx] += val.real; qR[idx] += val.real**2; sD[idx] += vald.real; qD[idx] += vald.real**2; idx += 1
            sR[idx] += val.imag; qR[idx] += val.imag**2; sD[idx] += vald.imag; qD[idx] += vald.imag**2; idx += 1
    out = np.empty((24,3))
    for k in range(24):
        mR = sR[k]/N; mD = sD[k]/N
        vR = qR[k]/N - mR*mR; vD = qD[k]/N - mD*mD
        se = math.sqrt(max(vR,0.0)/N + max(vD,0.0)/N)
        out[k,0] = mR - mD; out[k,1] = se; out[k,2] = abs(mR-mD)/se if se > 0 else 0.0
    return out

@njit
def test2_kernel(beta, eps, ntherm, nsteps, seed):
    state = np.array([np.uint64(seed)], dtype=np.uint64)
    U = np.empty((3,3), dtype=np.complex128)
    for i in range(3):
        for j in range(3): U[i,j] = 1.0+0j if i==j else 0j
    R = np.empty((3,3), dtype=np.complex128); Un = np.empty((3,3), dtype=np.complex128)
    s = 0.0; ss = 0.0
    for step in range(ntherm + nsteps):
        proposal_R(state, eps, R); mm(R, U, Un)
        tro = (U[0,0]+U[1,1]+U[2,2]).real; trn = (Un[0,0]+Un[1,1]+Un[2,2]).real
        dS = -beta*(trn - tro)/3.0
        if dS <= 0.0 or uniform(state) < math.exp(-dS):
            for i in range(3):
                for j in range(3): U[i,j] = Un[i,j]
        if step >= ntherm:
            v = (U[0,0]+U[1,1]+U[2,2]).real/3.0
            s += v; ss += v*v
    m = s/nsteps; var = ss/nsteps - m*m
    return m, math.sqrt(max(var,0.0)/nsteps)

def haar_su3(rng):
    z = (rng.standard_normal((3,3)) + 1j*rng.standard_normal((3,3)))/math.sqrt(2)
    q, r = np.linalg.qr(z); d = np.diag(r); ph = d/np.abs(d)
    q = q @ np.diag(ph.conj()); det = np.linalg.det(q); q[:,0] *= det.conj()
    return q

if __name__ == '__main__':
    t0 = time.time(); out = {}
    fnames = [f"{c}[{i},{j}]" for i in range(3) for j in range(3) for c in ('Re','Im')] + \
             [f"{c}Tr{k}" for k in (1,2,3) for c in ('Re','Im')]
    for eps in (0.15, 0.6, 2.4):
        res = test1(eps, 2_000_000, 777)
        worst = sorted(((float(res[k,2]), fnames[k], float(res[k,0]), float(res[k,1])) for k in range(24)), reverse=True)
        out[f'test1_eps_{eps}'] = {'max_z': worst[0][0], 'worst5': [{'f': w[1], 'diff': w[2], 'se': w[3], 'z': w[0]} for w in worst[:5]]}
        print(f"Test1 eps={eps}: max |z| = {worst[0][0]:.2f} ({worst[0][1]}), second {worst[1][0]:.2f} ({worst[1][1]})", flush=True)
    rng = np.random.default_rng(4242)
    N = 2_000_000
    trs = np.empty(N)
    for n in range(N): trs[n] = np.trace(haar_su3(rng)).real/3.0
    for beta, eps in ((2.0, 0.6), (6.0, 0.3), (10.0, 0.15)):
        w = np.exp(beta*trs); exact = float(np.sum(w*trs)/np.sum(w))
        se_exact = float(np.sqrt(np.sum(w**2*(trs-exact)**2))/np.sum(w))
        kern, se_k = test2_kernel(beta, eps, 10_000, 200_000, 999)
        z = abs(kern-exact)/math.sqrt(se_exact**2 + se_k**2)
        out[f'test2_beta_{beta}'] = {'exact': exact, 'se_exact': se_exact, 'kernel': float(kern), 'se_kernel': float(se_k), 'z': float(z)}
        print(f"Test2 beta={beta}: exact={exact:.5f}+/-{se_exact:.5f} kernel={kern:.5f}+/-{se_k:.5f} z={z:.2f}", flush=True)
    out['wall_seconds'] = time.time()-t0
    json.dump(out, open('ym_geometry_001d_symmetry_audit_output.json','w'), indent=1)
    print(f"DONE wall={out['wall_seconds']:.1f}s", flush=True)
