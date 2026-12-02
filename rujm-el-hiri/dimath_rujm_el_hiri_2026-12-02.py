#!/usr/bin/env python3
"""DIMATH pass over Rujm el-Hiri geometry — exploratory, at David Frank Hall's direction 2026-12-02.
Pipeline: DIMENSION -> WARP -> ORDER -> INVARIANT -> 4D PROJECTION -> SPECTRAL TEST.
Hard rule (DIMATH standing rule): report no stable scaling structure if none appears.
Data: published survey values (Aveni & Mizrachi 1998; Freikman; Wikipedia summaries of the surveys).
All published diameters are rounded ("approximately") — treated as such."""

import math

LAT = 32.9086
# Wall diameters (m), published rounded values; cairn first
diameters = [20, 50, 90, 110, 150]
labels_d = ["cairn", "wall1(semicircle)", "wall2", "wall3", "wall4(outer)"]
# Azimuths (deg): measured (Aveni & Mizrachi) + computed here at epoch 3000 BCE
azimuths = {
    "Hermon (computed)": 5.26,
    "NE gate / summer solstice sunrise (epoch)": 60.98,
    "equinox boulders": 90.00,
    "winter solstice sunrise (computed, no structure claimed)": 119.02,
    "SE gate (measured 151deg51min)": 151.85,
    "radial wall S (lit.)": 191.5,
    "radial wall W (lit.)": 268.5,
}

print("=== STAGE 1: DIMENSION (scale ladder) ===")
radii = [d/2 for d in diameters]
for lab, d, r in zip(labels_d, diameters, radii):
    print(f"  {lab}: diameter {d} m, radius {r} m")
ratios = [diameters[i+1]/diameters[i] for i in range(len(diameters)-1)]
diffs = [diameters[i+1]-diameters[i] for i in range(len(diameters)-1)]
logratios = [round(math.log(r),3) for r in ratios]
print(f"  successive ratios: {[round(r,3) for r in ratios]}")
print(f"  log-ratios: {logratios}  (constant would mean geometric progression)")
print(f"  successive differences: {diffs}  (constant would mean arithmetic progression)")
print(f"  all diameters multiples of 10: {all(d % 10 == 0 for d in diameters)} (published values are rounded - weak evidence)")
print("  VERDICT: no geometric or arithmetic scaling law in the published diameters.")

print("\n=== STAGE 2: WARP ===")
print("  Temporal warp: solstice sunrise azimuth drifts with obliquity:")
for yr, eps in [(3500,24.10),(3000,24.03),(2700,23.99),(2026,23.44)]:
    A = math.degrees(math.acos(math.sin(math.radians(eps))/math.cos(math.radians(LAT))))
    print(f"    {yr} BCE/CE eps={eps}: SS azimuth {A:.2f}")
print("  Spatial warp: outer wall oval 145 m EW x 155 m NS (eccentricity small); ring 3 has southern bulge.")
print("  Apparent-azimuth warp: refraction at 3 deg altitude = 0.23 deg; horizon altitude shifts sunrise azimuth ~1 deg.")

print("\n=== STAGE 3: ORDER ===")
items = sorted(azimuths.items(), key=lambda kv: kv[1])
prev = None
for name, az in items:
    sp = f"  spacing from previous: {az-prev:.2f}" if prev is not None else ""
    print(f"  {az:7.2f}  {name}{sp}")
    prev = az
print("  Note: SS->EQ spacing = EQ->WS spacing = 29.02 (symmetry identity, forced).")

print("\n=== STAGE 4: INVARIANT ===")
print("  Equinox azimuth 90.00 at every epoch (latitude-fixed).")
print("  Amplitude relation: SS+WS = 180 exactly (identity).")
print("  Azimuth ordering preserved under epoch warp (all solar azimuths drift together, none cross).")
print("  Declination decoding sin(dec)=cos(A)cos(phi) is epoch-independent as a relation.")
print("  No invariant scaling ratio found in radii (Stage 1).")

print("\n=== STAGE 5: 4D PROJECTION (azimuth -> declination -> calendar) ===")
for name, az in items:
    dec = math.degrees(math.asin(math.cos(math.radians(az))*math.cos(math.radians(LAT))))
    print(f"  {az:7.2f} -> declination {dec:7.2f}  ({name})")

print("\n=== STAGE 6: SPECTRAL TEST ===")
print("  Periodicities in play: annual cycle (SS/EQ/WS triplet = one harmonic family),")
print("  obliquity drift (41,000 yr), precession (26,000 yr; Fomalhaut azimuth drift 146.5->147.6 over 800 yr).")
print("  With 7 azimuths (2 computed, 1 OCR-uncertain in lit.), a frequency spectrum is underdetermined.")
print("  VERDICT: annual family confirmed by construction; no additional stable periodicity established.")
print("\nDIMATH PASS COMPLETE — exploratory; hard rule applied: no scaling structure claimed where none appears.")
