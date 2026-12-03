import numpy as np, json, math, sys, os
sys.path.insert(0, os.path.expanduser('~/workspace/ym-sim'))
import ym_longrun_stage1 as M
from numba import njit

@njit
def polar_factor(R, U):
    # A = R^dagger R (Hermitian, near I); A^{-1/2} via Newton-Schulz:
    # Y -> A^{1/2}, Z -> A^{-1/2}; U = R Z
    A = np.empty((3,3), dtype=np.complex128); Rd = np.empty((3,3), dtype=np.complex128)
    M.dagger(R, Rd); M.mm(Rd, R, A)
    Y = np.empty((3,3), dtype=np.complex128); Z = np.empty((3,3), dtype=np.complex128)
    T = np.empty((3,3), dtype=np.complex128); T2 = np.empty((3,3), dtype=np.complex128)
    for i in range(3):
        for j in range(3):
            Y[i,j] = A[i,j]; Z[i,j] = 1.0+0j if i==j else 0j
    for _ in range(30):
        M.mm(Z, Y, T)  # ZY
        for i in range(3):
            for j in range(3): T[i,j] = (3.0+0j if i==j else 0j) - T[i,j]
        M.mm(Y, T, T2)
        for i in range(3):
            for j in range(3): Y[i,j] = 0.5*T2[i,j]
        M.mm(T, Z, T2)
        for i in range(3):
            for j in range(3): Z[i,j] = 0.5*T2[i,j]
    M.mm(R, Z, U)

@njit
def proposal_R_v2(state, eps, R, a_out):
    a = np.empty(8)
    for k in range(8): a[k] = M.gauss(state); a_out[k] = a[k]
    H = np.empty((3,3), dtype=np.complex128)
    H[0,0] = a[2]/math.sqrt(3.0) + a[7]/math.sqrt(3.0)
    H[1,1] = -a[2]/math.sqrt(3.0) + a[7]/math.sqrt(3.0)
    H[2,2] = -2.0*a[7]/math.sqrt(3.0)
    H[0,1] = complex(a[0], -a[1]); H[1,0] = complex(a[0], a[1])
    H[0,2] = complex(a[3], -a[4]); H[2,0] = complex(a[3], a[4])
    H[1,2] = complex(a[5], -a[6]); H[2,1] = complex(a[5], a[6])
    nrm = 0.0
    for k in range(8): nrm += a[k]*a[k]
    sc = eps / math.sqrt(2.0*nrm) if nrm > 0 else 0.0
    H2 = np.empty((3,3), dtype=np.complex128); H3 = np.empty((3,3), dtype=np.complex128)
    M.mm(H, H, H2); M.mm(H2, H, H3)
    T = np.empty((3,3), dtype=np.complex128)
    for i in range(3):
        for j in range(3):
            T[i,j] = (1.0+0j if i==j else 0j) + 1j*sc*H[i,j] - 0.5*sc*sc*H2[i,j] - (1j/6.0)*sc**3*H3[i,j]
    polar_factor(T, R)
    det = (R[0,0]*(R[1,1]*R[2,2]-R[1,2]*R[2,1]) - R[0,1]*(R[1,0]*R[2,2]-R[1,2]*R[2,0])
           + R[0,2]*(R[1,0]*R[2,1]-R[1,1]*R[2,0]))
    ph = complex(math.cos(-math.atan2(det.imag, det.real)/3.0), math.sin(-math.atan2(det.imag, det.real)/3.0))
    for i in range(3):
        for j in range(3): R[i,j] *= ph

@njit
def proposal_from_a(a, eps, R):
    H = np.empty((3,3), dtype=np.complex128)
    H[0,0] = a[2]/math.sqrt(3.0) + a[7]/math.sqrt(3.0)
    H[1,1] = -a[2]/math.sqrt(3.0) + a[7]/math.sqrt(3.0)
    H[2,2] = -2.0*a[7]/math.sqrt(3.0)
    H[0,1] = complex(a[0], -a[1]); H[1,0] = complex(a[0], a[1])
    H[0,2] = complex(a[3], -a[4]); H[2,0] = complex(a[3], a[4])
    H[1,2] = complex(a[5], -a[6]); H[2,1] = complex(a[5], a[6])
    nrm = 0.0
    for k in range(8): nrm += a[k]*a[k]
    sc = eps / math.sqrt(2.0*nrm) if nrm > 0 else 0.0
    H2 = np.empty((3,3), dtype=np.complex128); H3 = np.empty((3,3), dtype=np.complex128)
    M.mm(H, H, H2); M.mm(H2, H, H3)
    T = np.empty((3,3), dtype=np.complex128)
    for i in range(3):
        for j in range(3):
            T[i,j] = (1.0+0j if i==j else 0j) + 1j*sc*H[i,j] - 0.5*sc*sc*H2[i,j] - (1j/6.0)*sc**3*H3[i,j]
    polar_factor(T, R)
    det = (R[0,0]*(R[1,1]*R[2,2]-R[1,2]*R[2,1]) - R[0,1]*(R[1,0]*R[2,2]-R[1,2]*R[2,0])
           + R[0,2]*(R[1,0]*R[2,1]-R[1,1]*R[2,0]))
    ph = complex(math.cos(-math.atan2(det.imag, det.real)/3.0), math.sin(-math.atan2(det.imag, det.real)/3.0))
    for i in range(3):
        for j in range(3): R[i,j] *= ph

@njit
def gen_v2(state, eps, n, store):
    R = np.empty((3,3), dtype=np.complex128); a = np.empty(8)
    for i in range(n):
        proposal_R_v2(state, eps, R, a)
        for x in range(3):
            for y in range(3): store[i,x,y] = R[x,y]

@njit
def equivariance_scan(state, eps, n):
    worst = 0.0; res_u = 0.0; res_d = 0.0
    Rp = np.empty((3,3), dtype=np.complex128); Rm = np.empty((3,3), dtype=np.complex128)
    Rd = np.empty((3,3), dtype=np.complex128); G = np.empty((3,3), dtype=np.complex128)
    a = np.empty(8); am = np.empty(8)
    for i in range(n):
        for k in range(8): a[k] = M.gauss(state); am[k] = -a[k]
        proposal_from_a(a, eps, Rp); proposal_from_a(am, eps, Rm)
        M.dagger(Rp, Rd)
        d = 0.0
        for x in range(3):
            for y in range(3): d += abs(Rd[x,y]-Rm[x,y])**2
        if math.sqrt(d) > worst: worst = math.sqrt(d)
        M.mm(Rd, Rp, G)
        for x in range(3):
            for y in range(3):
                v = abs(G[x,y] - (1.0 if x==y else 0.0))
                if v > res_u: res_u = v
        det = (Rp[0,0]*(Rp[1,1]*Rp[2,2]-Rp[1,2]*Rp[2,1]) - Rp[0,1]*(Rp[1,0]*Rp[2,2]-Rp[1,2]*Rp[2,0])
               + Rp[0,2]*(Rp[1,0]*Rp[2,1]-Rp[1,1]*Rp[2,0]))
        if abs(det-1.0) > res_d: res_d = abs(det-1.0)
    return worst, res_u, res_d

@njit
def chain_v2(state, beta, eps, nsteps, U, obs):
    R = np.empty((3,3), dtype=np.complex128); Un = np.empty((3,3), dtype=np.complex128); a = np.empty(8)
    for step in range(nsteps):
        proposal_R_v2(state, eps, R, a); M.mm(R, U, Un)
        dS = -2.0*beta*((Un[0,0]+Un[1,1]+Un[2,2]).real - (U[0,0]+U[1,1]+U[2,2]).real)
        if dS <= 0.0 or M.uniform(state) < math.exp(-dS):
            for i in range(3):
                for j in range(3): U[i,j] = Un[i,j]
        tr = U[0,0]+U[1,1]+U[2,2]
        obs[step,0] = tr.real; obs[step,1] = tr.real**2; obs[step,2] = (tr*np.conj(tr)).real

def haar_batch(rng, n):
    z = (rng.standard_normal((n,3,3)) + 1j*rng.standard_normal((n,3,3)))/math.sqrt(2)
    q, r = np.linalg.qr(z); d = np.diagonal(r, axis1=1, axis2=2)
    ph = d/np.abs(d); q = q * ph.conj()[:,None,:]
    det = np.linalg.det(q); q[:,:,0] *= det.conj()[:,None]
    return q

def test_funcs(Rs):
    tr = np.trace(Rs, axis1=1, axis2=2)
    R2 = Rs @ Rs; tr2 = np.trace(R2, axis1=1, axis2=2)
    R3 = R2 @ Rs; tr3 = np.trace(R3, axis1=1, axis2=2)
    cols = [Rs[:,i,j].real for i in range(3) for j in range(3)] + \
           [Rs[:,i,j].imag for i in range(3) for j in range(3)] + \
           [tr.real, tr.imag, tr2.real, tr2.imag, tr3.real, tr3.imag]
    return np.array(cols)

def batch_means_se(x, nb=50):
    n = len(x); bs = n//nb
    bm = np.array([x[i*bs:(i+1)*bs].mean() for i in range(nb)])
    return float(x.mean()), float(bm.std(ddof=1)/math.sqrt(nb))

if __name__ == '__main__':
    results = {}
    for eps in [0.6, 2.4]:
        st = np.array([np.uint64(31337 + int(eps*100))], dtype=np.uint64)
        worst, res_u, res_d = equivariance_scan(st, eps, 100000)
        results[f'T1_eps{eps}'] = {'max_equivariance_diff': float(worst), 'pass': bool(worst < 1e-10)}
        results[f'T3_eps{eps}'] = {'max_unitarity': float(res_u), 'max_det': float(res_d),
                                   'pass': bool(res_u < 1e-10 and res_d < 1e-10)}
        print(f'T1/T3 eps={eps}: equiv={worst:.2e} unit={res_u:.2e} det={res_d:.2e}', flush=True)
    st = np.array([np.uint64(777600)], dtype=np.uint64)
    Rs = np.empty((500000,3,3), dtype=np.complex128)
    gen_v2(st, 0.6, 500000, Rs)
    F = test_funcs(Rs); Fd = test_funcs(np.conj(np.transpose(Rs,(0,2,1))))
    n = Rs.shape[0]
    se = np.sqrt(F.var(axis=1, ddof=1)/n + Fd.var(axis=1, ddof=1)/n)
    z = np.abs(F.mean(axis=1)-Fd.mean(axis=1))/se
    results['T2'] = {'max_abs_z': float(z.max()), 'pass': bool(z.max() <= 5.0)}
    print(f'T2: max|z|={z.max():.2f} pass={z.max() <= 5.0}', flush=True)
    del Rs, F, Fd
    rng = np.random.default_rng(20261202)
    Haar = haar_batch(rng, 2000000)
    trH = np.trace(Haar, axis1=1, axis2=2)
    obsH = np.array([trH.real, trH.real**2, np.abs(trH)**2])
    results['T4'] = {}
    for beta in [2.0, 6.0, 10.0]:
        w = np.exp(2.0*beta*(trH.real - trH.real.max()))
        exact = (obsH * w).sum(axis=1)/w.sum()
        exact_se = np.array([batch_means_se((obsH[k]*w)/w.mean(), 50)[1] for k in range(3)])
        st2 = np.array([np.uint64(555000 + int(beta))], dtype=np.uint64)
        U = np.eye(3, dtype=complex); obs = np.zeros((200000,3))
        chain_v2(st2, beta, 0.6, 200000, U, obs)
        zs = []
        for k in range(3):
            m, s = batch_means_se(obs[20000:,k], 50)
            zs.append(abs(m - exact[k])/math.sqrt(s**2 + exact_se[k]**2))
        results['T4'][str(beta)] = {'z': [float(x) for x in zs], 'pass': bool(max(zs) <= 3.0)}
        print(f'T4 beta={beta}: z={[round(float(x),2) for x in zs]} pass={max(zs) <= 3.0}', flush=True)
    results['verdict'] = bool(all(v['pass'] for k, v in results.items() if isinstance(v, dict) and 'pass' in v)
                              and all(v['pass'] for v in results['T4'].values()))
    json.dump(results, open(os.path.expanduser('~/workspace/ym-sim/ym_kernel_v2_tests_output.json'),'w'), indent=1)
    print('KERNEL V2 VERDICT:', 'PASS' if results['verdict'] else 'FAIL', flush=True)
