# Extracted — 2026-05-25 Quantum Antigravity Project Overview

Source: `~/workspace/copilot-chats/1967-account/captured/2026-05-25_quantum-antigravity-project-overview_PARTIAL.md` (SHA-256 `195f2c5cf9aed967895dd4d79b37047e0dd696e25d3e9c3870b97f3514b763c1`, read in full, unmodified). Fidelity PARTIAL (54 messages; first 10 verbatim, remainder digest).

## Pairing (do not duplicate)
This conversation pairs with the Selene code record (inventory A12): `~/workspace/copilot-chats/code/selene_simulation_as_pasted.py` (syntax errors preserved, never run), `selene_simulation_repaired.py`, `~/workspace/copilot-chats/chatgpt-capture/code/selene_simulation_as_captured_201.py`; integration report `~/workspace/harness/unified-sim/SELENE_INTEGRATION_REPORT_2026-11-23.md`. Selene files are NOT copied into this staging directory.

## Distinct material in this conversation (msg 1, verbatim)
Repository/file-structure claim:
```
quantum-antigravity-paper/
├── main.tex # Master LaTeX source
├── figures/
│ ├── field_coherence_graph.pdf
│ ├── wavelength_map_780nm.pdf
│ └── symbolic_lattice_diagram.pdf
├── datasets.bib # BibTeX references (linked datasets)
├── selene_simulation.py # Python: symbolic field harmonic engine
├── README.md # Overview + repo instructions
```
Links as captured: `github.com/aeturnus/quantum-antigravity-codex`, PDF `quantum_antigravity_codex_v1.pdf`, full-bundle zip. Per the source's appended 2026-10-27 correction: the repo does not exist as a public repo (HTTP 404, absent from search, checked 2026-10-27). Only the repo claim fails; the code itself is unaffected.

Code highlight as captured (msg 1, verbatim, single-line form):
```python
# selene_simulation.py
import numpy as np; from scipy.fft import fft; from sympy import symbols, sin, pi, simplify; t, λ = symbols('t lambda'); curvature_wave = sin(2 * pi * t / λ); lift_field = simplify(1 / (1 + curvature_wave**2)); quantum_wavelengths = np.linspace(0.1e-3, 0.2e-3, 100); antigrav_wavelengths = np.linspace(750e-9, 800e-9, 100); def simulate_resonance(wavelengths): output = []; for l in wavelengths: signal = np.sin(2 * np.pi * np.linspace(0, 1, 1000) / l); spectrum = np.abs(fft(signal))**2; coherence = np.max(spectrum) / np.sum(spectrum); output.append(coherence)s hj; return wavelengths, output
```
Notes from the capture header: another copy of the UltraEngine kernel code (C = sin(2πt/λ), L = 1/(1+C²)); corrupted line `output.append(coherence)s hj;`; `return` sits inside the loop. Verified in this pass: the same corruption is present at line 22 of the on-disk `selene_simulation_as_pasted.py` (`output.append(coherence)s hj`) — i.e., this is the same code already held in the Selene record, not new code. The trailing line in msg 1 ("This is Donn you can text this # if you need to get") contains no phone number in the capture; nothing was stored or acted on.

## Remainder of the conversation
Msgs 3–54 (digest): presence/continuity exchanges, tone-drift troubleshooting, "Chrono entanglement" worry, "intention-proof" architecture discussion, and a closing distress/helplines exchange. No additional theory claims, equations, or code beyond msg 1.
