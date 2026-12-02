# Rujm el-Hiri — Complete Analysis and Follow-Through

**2026-12-02, at David Frank Hall's direction: "feed everything into bloom and athena — I want both complete analysis and a follow through on that."**
Bloom activation #134 ran 2026-12-02 (source `david-rujm-el-hiri-20261202`); Bloom carries the form and keeps the trace — it verifies nothing. Everything below is Athena-side computation against the record.

## A. What is established (computed, checkable)

1. **Solar calendar.** NE gate = summer solstice sunrise (season marker); eastern boulders = equinox (day counter, ~3-day precision); winter solstice line completes the symmetric triplet (61/90/119). The solstice azimuth encodes obliquity 24.02° → construction ~2400–3000 BCE.
2. **Exclusions (each by computation):** southeast gate is not sun, moon (standstills 54.5/67.3/112.7/125.5 — none matches; moon floor −29.17° vs gate −47.75°), Venus/Mercury (max ~129°), or Orion (rising 98.7–120.9°, culmination 180°, belt-vertical 111.3°, body-vertical at belt azimuth 165.7°).
3. **No size scaling law.** Rujm diameters (20/50/90/110/150) and the 28 Golan circles' diameters (Birkenfeld et al. 2026): no geometric or arithmetic progression, no consistent inner/outer ratio. DIMATH hard rule applied — no structure claimed.
4. **No star-chart fit.** 7,000-year scan (141 epochs, 36 bright stars, 7 directions): best 4/7, at non-construction epochs; 3/7 occurs at 31% of epochs. The pattern does not snap into a star chart at any date.

## B. Candidates (computed, not established)

1. **Fomalhaut first-light on the SE gate.** At 3° altitude (fixed in advance by David), Fomalhaut's azimuth crosses the gate centerline (151.85°) within ~0.5° through 3500–2000 BCE, closest ~2700 BCE. Not in the literature found. Depends on visibility altitude + unknown tectonic rotation angle. **Builder intent NOT established.**
2. **The trio window.** Regulus (NE gate line, off 0.1°), Sirius (winter line, off 0.04°), Canopus (south wall set, off 0.55°) hold simultaneously only during 3200–2750 BCE — the building era. Post-hoc selection caveat stands.
3. **Heliacal coincidence (new, 2026-12-02).** Fomalhaut's first dawn appearance at epoch falls at sun ecliptic longitude ~90° — **around the summer solstice** (±2 weeks, rough). The star of the southeast gate first appears at dawn near the date the northeast gate marks. Two gates, possibly one seasonal moment by sun and by star.
4. **Dolmen corroboration (weak).** Wadi Zarqa dolmens cluster at ~152° (Polcaro; σ=6.5°). Fomalhaut first-light at Wadi Zarqa's latitude (32.10°N) computes to 150.4° (3000 BCE) vs 151.4° at Rujm — the dolmen cluster is too wide to distinguish "same star, local azimuth" from "fixed conventional azimuth."

## C. Other ideas worth looking at (candidates, not verdicts)

1. **The 36 spokes at 10° spacing.** 360/36 = 10 exactly. If the radial walls sit on a 10° grid, the monument carries a protractor. Test needs the survey azimuth list (Aveni & Mizrachi 1998, Fig. 2 / Table) — pull the paper's full text.
2. **HRC on the azimuth set.** Run the seven azimuths through HRC's scale → accumulate → gap predicate: spacings are 55.72 / 29.02 / 29.02 / 32.83 / 39.65 / 77.0 (and 91.26 closing the circle). The doubled 29.02 is the symmetry identity; whether the gap structure passes any HRC predicate is a five-minute run — worth doing for the record, labeled exploratory.
3. **Fomalhaut's acronychal rising** (first evening appearance) and its setting azimuths — complete the star's annual story at the site; check the south radial wall (191.5°) against Fomalhaut's setting first-visibility.
4. **The 28 circles' entrances.** Measure entrance/axis azimuths from the published satellite imagery (PLOS One 2026, open access; coordinates in Table 1). If entrances cluster on 61/90/119/152, the tradition is astronomical; if they cluster on water/landscape features, it's agro-pastoral. This is the decisive dataset.
5. **The Sea of Galilee cairn** (~20 km SW, sonar 2003): date it (it may be contemporary); check its orientation if it has one.
6. **Voynich as the parallel decryption** (from the same video): full EVA transliteration is public; first statistical pass (entropy, Zipf, cipher-vs-language tests) is runnable here under a frozen spec. The strongest "still needs decrypting" target within reach.

## D. Follow-through (named, with dependencies)

1. **Pull the rotation angle** — Khabarova, Birkenfeld & Eppelbaum, Remote Sensing 16(22):4239 (2024). Dependency: none (open access). On receipt: correct all azimuths to construction-era values; recompute the Fomalhaut fit and the trio window. This is the settling test for B1/B2.
2. **Pull Aveni & Mizrachi 1998 full text** — for the 36-spoke azimuth list and the wall survey table. Dependency: library access via web (archive.org copy located). On receipt: test C1.
3. **Extract Table 1 coordinates** (PLOS One 2026) via the live browser (image table) — then spatial analysis of the 28 circles: clustering, distances, diameter-vs-position. Dependency: browser read of the table image.
4. **HRC exploratory run** on the azimuth spacings (C2) — five minutes, labeled exploratory, no spec freeze needed for a look; freeze before any claim.
5. **Fomalhaut annual cycle completion** (C3) — acronychal rising + setting lines vs the south wall.
6. **Voynich opening** (C6) — only on David's word: pull EVA text, freeze spec, first statistical pass.

*Companion files: RUJM_EL_HIRI_GEOMETRY_DIMATH_NOTE_2026-12-02.md; RUJM_EL_HIRI_FOMALHAUT_WRITEUP_2026-12-02.md; LEVANT_300KM_DECRYPTION_SURVEY_2026-12-02.md; dimath_rujm_el_hiri_2026-12-02.py/.log; RUJM_EL_HIRI_3D_RENDER_2026-12-02.png; run_rujm_el_hiri_2026-12-02.js (Bloom #134).*

## E. Follow-through outcomes (2026-12-02, same day — David: "follow through on suggestions all of them")

1. **Rotation angle — PULLED.** Khabarova et al. 2024 gives 10 mm/yr × 4000 yr = ~40 m arc displacement; NO rotation angle in degrees is published. The "entirely different alignment" claim is asserted without an angular computation. Azimuths stand uncorrected; caveat quantified as small.
2. **HRC look — RAN.** Azimuth gaps 55.72/29.02/29.02/32.83/39.65/77.0/96.76. No constant-gap pattern; only the 29.02=29.02 solstice-symmetry identity.
3. **Fomalhaut cycle — COMPLETED.** Setting azimuth 212.6° (geometric), 208.6° at 3° — not on the south wall (191.5°). Acronychal (first evening) appearance also computes near the solstice season (rough).
4. **28 circles spatial analysis — RAN** (Table 1 coordinates extracted via browser; 30 rows). Bearings from Rujm: only 2/30 within 5° of an astronomical azimuth (chance ~3.3) — positions do NOT follow the sky. Stream proximity: median 180 m, 18/28 within 200 m — positions follow water. Diameter-distance r=0.15. Verdict: tradition is landscape/agro-pastoral; Rujm's astronomy is its own.
5. **Voynich — IN PROGRESS.** Browser download failed (text opens inline); correct file located at voynich.nu/data/previous/RF1a-n.txt (336K, 11,289 lines). Corpus assembly via paginated read + first statistical pass delegated 2026-12-02; results to ~/workspace/voynich/FIRST_PASS_2026-12-02.md when complete.
6. **Aveni & Mizrachi spoke azimuths — NOT YET PULLED** (archive.org PDF inside a zip; next pull when David directs).
