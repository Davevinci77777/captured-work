# Generating script for ancient_sqrt2_comparison.json (preserved 2026-12-02 per cross-audit)
import math, json
true = math.sqrt(2)
systems = {}
systems['Babylonian sexagesimal (YBC 7289)'] = 1 + 24/60 + 51/3600 + 10/216000
x = true; terms = []; rem = x
for _ in range(5):
    n = math.ceil(1/rem); terms.append(n); rem -= 1/n
    if rem <= 0: break
systems['Egyptian unit fractions (greedy 5-term)'] = sum(1/n for n in terms)
systems['Greek side-and-diagonal (99/70)'] = 99/70
systems['Indian Sulba Sutra'] = 1 + 1/3 + 1/12 - 1/408
systems['Chinese decimal (1.414)'] = 1.414
systems['Maya vigesimal (1.8.5)'] = 1 + 8/20 + 5/400
out = {}
for k, v in systems.items():
    out[k] = {'value': round(v, 8), 'abs_error': f"{abs(v-true):.3e}", 'correct_digits': round(-math.log10(abs(v-true)), 1)}
json.dump(out, open('ancient_sqrt2_comparison.json','w'), indent=1)
print(json.dumps(out, indent=1))
