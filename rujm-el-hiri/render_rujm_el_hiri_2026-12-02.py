#!/usr/bin/env python3
"""3D render of Rujm el-Hiri geometry + what it points to. Epoch 3000 BCE, lat 32.9086N.
Data-true: ring radii from published surveys; azimuths measured/computed 2026-12-02.
Second panel: the 4th dimension (time) — sunrise azimuth through the year, gate lines marked."""

import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa

LAT = math.radians(32.9086)
EPS = math.radians(24.03)  # obliquity ~3000 BCE
DOME = 160.0  # sky dome radius (m, schematic)

def altaz_from_dec_H(dec_deg, H_deg):
    d = math.radians(dec_deg); H = math.radians(H_deg)
    alt = math.asin(math.sin(LAT)*math.sin(d) + math.cos(LAT)*math.cos(d)*math.cos(H))
    A = math.atan2(math.sin(H), math.cos(H)*math.sin(LAT) - math.tan(d)*math.cos(LAT))
    az = (math.degrees(A) + 180) % 360
    return math.degrees(alt), az

def to_xyz(alt_deg, az_deg, R=DOME):
    a = math.radians(alt_deg); z = math.radians(az_deg)
    # x = east, y = north, z = up ; azimuth from north, clockwise
    return (R*math.cos(a)*math.sin(z), R*math.cos(a)*math.cos(z), R*math.sin(a))

def path(dec_deg, label, color, ax, lw=1.6, ls="-"):
    xs, ys, zs = [], [], []
    for H in np.linspace(-180, 180, 361):
        alt, az = altaz_from_dec_H(dec_deg, H)
        if alt >= -1:
            x, y, z = to_xyz(max(alt, 0), az)
            xs.append(x); ys.append(y); zs.append(z)
    ax.plot(xs, ys, zs, color=color, lw=lw, ls=ls, label=label)

fig = plt.figure(figsize=(13, 8))
ax = fig.add_subplot(121, projection="3d")

# ground rings: radii (m) cairn 10, walls 25/45/55/75
theta = np.linspace(0, 2*np.pi, 200)
for r, c in [(10, "#8b7355"), (25, "#5a5a5a"), (45, "#5a5a5a"), (55, "#5a5a5a"), (75, "#3a3a3a")]:
    ax.plot(r*np.sin(theta), r*np.cos(theta), np.zeros_like(theta), color=c, lw=2 if r == 75 else 1.4)
# cairn
ax.plot([0], [0], [5], marker="^", color="#8b7355", markersize=10)

# horizon circle
ax.plot(DOME*np.sin(theta), DOME*np.cos(theta), np.zeros_like(theta), color="#bbbbbb", lw=0.8, ls=":")

# sightlines from center to horizon
sights = [
    (60.98, "#e67e22", "NE gate - summer solstice sunrise 61.0"),
    (90.00, "#27ae60", "equinox boulders 90.0"),
    (119.02, "#95a5a6", "winter solstice sunrise 119.0 (computed)"),
    (151.85, "#8e44ad", "SE gate 151.85 - Fomalhaut first light"),
    (5.26, "#2980b9", "Mt Hermon 5.3"),
    (268.5, "#16a085", "west radial wall 268.5 - equinox sunset line"),
]
for az, c, lab in sights:
    x, y, z = to_xyz(0, az)
    ax.plot([0, x], [0, y], [0, 0], color=c, lw=1.6, label=lab)

# sun paths (epoch)
path(24.03, "sun path: summer solstice", "#e67e22", ax)
path(0.0, "sun path: equinox", "#27ae60", ax)
path(-24.03, "sun path: winter solstice", "#7f8c8d", ax)
# Fomalhaut path (epoch dec -45.04)
path(-45.04, "Fomalhaut path (max alt 12.1)", "#8e44ad", ax, lw=2.0)

# Fomalhaut first-visibility point at 3 deg altitude
x, y, z = to_xyz(3.0, 151.39)
ax.plot([x], [y], [z], marker="*", color="#8e44ad", markersize=16)

# cardinal labels
for az, t in [(0, "N"), (90, "E"), (180, "S"), (270, "W")]:
    x, y, z = to_xyz(0, az, DOME*1.08)
    ax.text(x, y, 2, t, fontsize=11, ha="center", fontweight="bold")

ax.set_xlim(-DOME, DOME); ax.set_ylim(-DOME, DOME); ax.set_zlim(0, DOME*0.75)
ax.set_xlabel("east (m)"); ax.set_ylabel("north (m)"); ax.set_zlabel("up (m)")
ax.set_title("Rujm el-Hiri - geometry and what it points to (epoch 3000 BCE)", fontsize=11)
ax.view_init(elev=28, azim=-52)
ax.legend(loc="upper left", fontsize=6.5, framealpha=0.9)

# Panel 2: time (4th dimension) - sunrise azimuth through the year
ax2 = fig.add_subplot(122)
days = np.arange(0, 366)
lam = 2*np.pi*(days - 80)/365.25  # day 80 ~ equinox
dec_sun = np.degrees(np.arcsin(np.sin(EPS)*np.sin(lam)))
az_rise = np.degrees(np.arccos(np.sin(np.radians(dec_sun))/math.cos(LAT)))
ax2.plot(days, az_rise, color="#e67e22", lw=2, label="sunrise azimuth through the year")
for az, c, lab in [(60.98, "#e67e22", "NE gate 61.0"), (90.0, "#27ae60", "equinox 90.0"),
                   (119.02, "#7f8c8d", "winter solstice 119.0"), (151.85, "#8e44ad", "SE gate 151.85")]:
    ax2.axhline(az, color=c, ls="--", lw=1.2, label=lab)
ax2.set_xlabel("day of year"); ax2.set_ylabel("sunrise azimuth (deg)")
ax2.set_title("Time, the 4th dimension: the year the stones track", fontsize=11)
ax2.legend(fontsize=7.5, loc="center right")
ax2.grid(alpha=0.3)
ax2.annotate("the sun never rises\nat 151.85 - that line\nbelongs to a star", xy=(200, 151.85), xytext=(150, 138),
             fontsize=8, color="#8e44ad",
             arrowprops=dict(arrowstyle="->", color="#8e44ad"))

plt.tight_layout()
out = "/home/hatch/workspace/harness/RUJM_EL_HIRI_3D_RENDER_2026-12-02.png"
plt.savefig(out, dpi=170)
print("saved", out)
