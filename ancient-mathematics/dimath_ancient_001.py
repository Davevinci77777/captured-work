import math, json
true = math.sqrt(2)
systems = {
 'Babylonian sexagesimal': (1 + 24/60 + 51/3600 + 10/216000, 'historical artifact (YBC 7289)'),
 'Egyptian unit fractions': (1 + 1/3 + 1/13 + 1/253 + 1/218201, 'constructed (modern greedy)'),
 'Greek side-and-diagonal': (99/70, 'historical method'),
 'Indian Sulba': (1 + 1/3 + 1/12 - 1/408, 'historical artifact'),
 'Chinese decimal': (1.414, 'illustrative rounding'),
 'Maya vigesimal': (1 + 8/20 + 5/400, 'constructed illustration'),
}
out = {}
for name, (d, grade) in systems.items():
    rep_err = abs(d - true)
    rec_err = abs(d*d - 2)              # recoverability: square represented d, compare to 2
    # conversion round trip: decimal (10 dp) -> back (value unchanged numerically; loss = representation granularity)
    dec = round(d, 10)
    conv_err = abs(dec - d)
    out[name] = {'d': round(d, 8), 'representation_error': f"{rep_err:.3e}",
                 'recoverability_error_|d2-2|': f"{rec_err:.3e}",
                 'conversion_roundtrip_error': f"{conv_err:.3e}",
                 'relationship_survives': bool(rec_err < 0.01), 'grade': grade}
out['CONTROL decimal float64'] = {'d': true, 'representation_error': f"{abs(true-math.sqrt(2)):.3e}",
  'recoverability_error_|d2-2|': f"{abs(true*true-2):.3e}", 'relationship_survives': True, 'grade': 'control'}
out['CONTROL exact symbolic'] = {'d': 'sqrt(2)', 'representation_error': '0 (by construction)',
  'recoverability_error_|d2-2|': '0 (by construction)', 'relationship_survives': True, 'grade': 'control'}
print(json.dumps(out, indent=1))
json.dump(out, open('dimath_ancient_001_output.json','w'), indent=1)
