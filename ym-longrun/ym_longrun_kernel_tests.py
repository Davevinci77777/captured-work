import numpy as np, json, math, time, sys, os
sys.path.insert(0, os.path.expanduser('~/workspace/ym-sim'))
import ym_longrun_stage1 as M
from numba import njit

@njit
def gen_proposals(state, eps, n, store):
    R = np.empty((3,3), dtype=np.complex128)
    for i in range(n):
        M.proposal_R(state, eps, R)
        for a in range(3):
            for b in range(3): store[i,a,b] = R[a,b]

@njit
def chain_single_link(state, beta, eps, nsteps, U, obs):
    R = np.empty((3,3), dtype=np.complex128); Un = np.empty((3,3), dtype=np.complex128)
    for step in range(nsteps):
        M.proposal_R(state, eps, R); M.mm(R, U, Un)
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
    return np.array(cols)  # 24 x n

def batch_means_se(x, nb=50):
    n = len(x); bs = n//nb
    bm = np.array([x[i*bs:(i+1)*bs].mean() for i in range(nb)])
    return float(x.mean()), float(bm.std(ddof=1)/math.sqrt(nb))

results = {}
# Test 3 first (fast): residuals at eps=2.4
state = np.array([np.uint64(424242)], dtype=np.uint64)
store = np.empty((100000,3,3), dtype=np.complex128)
gen_proposals(state, 2.4, 100000, store)
gram = np.conj(np.transpose(store,(0,2,1))) @ store
res_u = float(np.max(np.abs(gram - np.eye(3))))
res_d = float(np.max(np.abs(np.linalg.det(store) - 1.0)))
results['test3'] = {'max_unitarity_residual': res_u, 'max_det_residual': res_d, 'pass': bool(res_u < 1e-10 and res_d < 1e-10)}
print('Test3:', results['test3'], flush=True)

# Test 1
results['test1'] = {}
for eps in [0.15, 0.6, 2.4]:
    st = np.array([np.uint64(777000 + int(eps*100))], dtype=np.uint64)
    Rs = np.empty((2000000,3,3), dtype=np.complex128)
    gen_proposals(st, eps, 2000000, Rs)
    F = test_funcs(Rs); Fd = test_funcs(np.conj(np.transpose(Rs,(0,2,1))))
    n = Rs.shape[0]
    m1 = F.mean(axis=1); m2 = Fd.mean(axis=1)
    se = np.sqrt(F.var(axis=1, ddof=1)/n + Fd.var(axis=1, ddof=1)/n)
    z = np.abs(m1-m2)/se
    results['test1'][str(eps)] = {'max_abs_z': float(z.max()), 'pass': bool(z.max() <= 5.0)}
    print(f'Test1 eps={eps}: max|z|={z.max():.2f} pass={z.max() <= 5.0}', flush=True)
    del Rs, F, Fd

# Test 2
rng = np.random.default_rng(20261202)
Haar = haar_batch(rng, 2000000)
trH = np.trace(Haar, axis1=1, axis2=2)
obsH = np.array([trH.real, trH.real**2, np.abs(trH)**2])
results['test2'] = {}
for beta in [2.0, 6.0, 10.0]:
    w = np.exp(2.0*beta*(trH.real - trH.real.max()))
    exact = (obsH * w).sum(axis=1)/w.sum()
    exact_se = np.array([batch_means_se((obsH[k]*w)/w.mean(), 50)[1] for k in range(3)])
    st = np.array([np.uint64(555000 + int(beta))], dtype=np.uint64)
    U = np.eye(3, dtype=complex); obs = np.zeros((200000,3))
    chain_single_link(st, beta, 0.6, 200000, U, obs)
    zs = []
    for k in range(3):
        m, s = batch_means_se(obs[20000:,k], 50)
        zs.append(abs(m - exact[k])/math.sqrt(s**2 + exact_se[k]**2))
    results['test2'][str(beta)] = {'z': [float(x) for x in zs], 'pass': bool(max(zs) <= 3.0)}
    print(f'Test2 beta={beta}: z={[round(x,2) for x in zs]} pass={max(zs) <= 3.0}', flush=True)

results['verdict'] = bool(results['test3']['pass'] and all(v['pass'] for v in results['test1'].values()) and all(v['pass'] for v in results['test2'].values()))
json.dump(results, open(os.path.expanduser('~/workspace/ym-sim/ym_longrun_kernel_tests_output.json'),'w'), indent=1)
print('KERNEL TESTS VERDICT:', 'PASS' if results['verdict'] else 'FAIL', flush=True)
