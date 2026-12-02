import json, math

# Input dataset (Aveni & Mizrachi 1998, Tables 1-2, via archive.org OCR)
RADII_M = [70.6, 51.5, 32.4, 23.6, 19.1, 14.8, 9.7]  # outer -> inner
RADIAL_AZ = [57, 102.5, 126, 191.5, 231.5, 243.3, 268.5, 321]
GATES = {'NE_wall1_center': 60+50/60, 'SE_wall1_center': 151+51/60}
EQUINOX_STONES = [83+17/60, 90+51/60, 107+51/60]

def xy(r, az_deg):
    a = math.radians(az_deg)
    return [round(r*math.sin(a), 3), round(r*math.cos(a), 3)]  # x east, y north

vertices = []
for ri, r in enumerate(RADII_M):
    for az in RADIAL_AZ:
        vertices.append({'id': f'R{ri}_A{az}', 'ring': ri, 'radius_m': r, 'azimuth_deg': az, 'xy_m': xy(r, az)})

edges_est, edges_unres = [], []
# circumferential: adjacent azimuths on same ring (established: ring wall surveyed)
azs = sorted(RADIAL_AZ)
for ri in range(len(RADII_M)):
    for i in range(len(azs)):
        a, b = azs[i], azs[(i+1) % len(azs)]
        edges_est.append({'from': f'R{ri}_A{a}', 'to': f'R{ri}_A{b}', 'kind': 'circumferential', 'status': 'established'})
# radial: adjacent rings along published azimuth (unresolved per-wall span)
for az in RADIAL_AZ:
    for ri in range(len(RADII_M)-1):
        edges_unres.append({'from': f'R{ri}_A{az}', 'to': f'R{ri+1}_A{az}', 'kind': 'radial', 'status': 'unresolved_per_wall_span'})

# faces: established only if all 4 edges established -> radial edges unresolved => 0 established faces
faces_est = []
faces_cand = []
for ri in range(len(RADII_M)-1):
    for i in range(len(azs)):
        a, b = azs[i], azs[(i+1) % len(azs)]
        faces_cand.append({'corners': [f'R{ri}_A{a}', f'R{ri}_A{b}', f'R{ri+1}_A{b}', f'R{ri+1}_A{a}'], 'status': 'candidate_unresolved'})

out = {
 'input_dataset': {'radii_m': RADII_M, 'radial_azimuths_deg': RADIAL_AZ, 'gates_deg': GATES, 'equinox_stones_deg': EQUINOX_STONES,
   'provenance': 'Aveni & Mizrachi 1998 Tables 1-2 via archive.org OCR; azimuths cross-checked vs Polcaro 2009'},
 'counts': {'vertices': len(vertices), 'edges_established': len(edges_est), 'edges_unresolved': len(edges_unres),
            'faces_established': len(faces_est), 'faces_candidate': len(faces_cand)},
 'vertices': vertices, 'edges_established': edges_est, 'edges_unresolved': edges_unres,
 'faces_candidate': faces_cand,
 'unresolved_items': ['per-wall ring spans for all 8 published radial azimuths',
   'azimuths of remaining ~26-28 radial walls (paper counts ~34-36)',
   'ancient (reconstructed) orientations - not attempted in this run',
   'gate widths/edges as graph elements - azimuths recorded, not graphed'],
}
json.dump(out, open('ym_geometry_001a_v11_output.json','w'), indent=1)
print(json.dumps(out['counts'], indent=1))
print('unresolved:', len(out['unresolved_items']))
