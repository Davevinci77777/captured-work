# Generating script for ancient_diagonal_experiment.json (preserved 2026-12-02 per cross-audit)
import math, json
true = 30*math.sqrt(2)
out = {}
bab_sqrt2 = 1 + 24/60 + 51/3600 + 10/216000
out['Babylonian'] = {'result': round(30*bab_sqrt2, 6), 'error': f"{abs(30*bab_sqrt2-true):.2e}"}
egy_sqrt2 = 1 + 1/3 + 1/13 + 1/253
out['Egyptian'] = {'result': round(30*egy_sqrt2, 6), 'error': f"{abs(30*egy_sqrt2-true):.2e}"}
sulba = 1 + 1/3 + 1/12 - 1/408
out['Indian'] = {'result': round(30*sulba, 6), 'error': f"{abs(30*sulba-true):.2e}"}
maya_sqrt2 = 1 + 8/20 + 5/400
out['Maya'] = {'result': round(30*maya_sqrt2, 6), 'error': f"{abs(30*maya_sqrt2-true):.2e}"}
json.dump(out, open('ancient_diagonal_experiment.json','w'), indent=1)
print(json.dumps(out, indent=1))
