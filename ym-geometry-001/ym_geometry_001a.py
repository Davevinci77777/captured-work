import json
from collections import Counter

RADII_UNITS = [2, 3, 4, 5, 7, 11, 15]   # x 4.70 m, Aveni & Mizrachi Table 2
UNIT_M = 4.70

def build(n_spokes):
    # vertices: ('c',) center; (ring_idx, spoke_idx)
    V = [('c',)] + [(r, s) for r in range(len(RADII_UNITS)) for s in range(n_spokes)]
    E = []
    # ring arcs
    for r in range(len(RADII_UNITS)):
        for s in range(n_spokes):
            E.append(((r, s), (r, (s+1) % n_spokes)))
    # radial segments between rings
    for r in range(len(RADII_UNITS)-1):
        for s in range(n_spokes):
            E.append(((r, s), (r+1, s)))
    # center to innermost ring
    for s in range(n_spokes):
        E.append((('c',), (0, s)))
    # faces: annular sectors (between ring r and r+1, spokes s and s+1) + inner triangles (center, ring0)
    F = []
    for r in range(len(RADII_UNITS)-1):
        for s in range(n_spokes):
            F.append([(r, s), (r, (s+1) % n_spokes), (r+1, (s+1) % n_spokes), (r+1, s)])
    for s in range(n_spokes):
        F.append([('c',), (0, s), (0, (s+1) % n_spokes)])
    return V, E, F

def analyze(name, n_spokes):
    V, E, F = build(n_spokes)
    deg = Counter()
    for a, b in E:
        deg[a] += 1; deg[b] += 1
    euler = len(V) - len(E) + (len(F) + 1)  # +1 outer face
    out = {
        'variant': name, 'n_spokes': n_spokes,
        'V': len(V), 'E': len(E), 'F_inner': len(F),
        'euler_V_minus_E_plus_F_incl_outer': euler,
        'degree_distribution': dict(sorted(Counter(deg.values()).items())),
        'ring_cycle_lengths_edges': [n_spokes]*len(RADII_UNITS),
        'ring_radii_m': [round(u*UNIT_M, 1) for u in RADII_UNITS],
        'plaquette_count': len(F),
    }
    return out

res = {'Graph-R': analyze('Graph-R (36 even spokes)', 36),
       'Graph-M': analyze('Graph-M (8 measured azimuths)', 8)}
print(json.dumps(res, indent=1))
json.dump(res, open('ym_geometry_001a_output.json','w'), indent=1)
