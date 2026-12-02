import numpy as np, json
RADII = [9.4, 14.1, 18.8, 23.5, 32.9, 51.7, 70.5]; NS = 36; NR = len(RADII)
I = np.eye(3, dtype=complex)
# identity links: every ring Wilson loop = product of identities = I, Tr = 3
rings = []
for r in range(NR):
    M = np.eye(3, dtype=complex)
    for s in range(NS): M = M @ I
    rings.append({'ring': r, 'radius_m': RADII[r], 'identity_Tr': float(np.trace(M).real), 'dev_from_3': float(abs(np.trace(M)-3))})
print(json.dumps(rings, indent=1))
json.dump(rings, open('identity_ring_addendum_output.json','w'), indent=1)
