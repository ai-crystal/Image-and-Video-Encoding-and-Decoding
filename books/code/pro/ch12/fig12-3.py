# -*- coding: utf-8 -*-
"""图 12-3  几何划分（GPM）的若干划分线：角度与偏移两组参数确定一条直线。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import figstyle as S

cases = [(0, 0.0), (20, 0.18), (45, -0.12), (70, 0.15), (90, -0.05), (135, 0.20)]

S.setup()
fig, axes = plt.subplots(2, 3, figsize=(6.4, 4.5))
fig.subplots_adjust(left=0.03, right=0.97, top=0.98, bottom=0.03, wspace=0.12, hspace=0.22)

n = 240
u = np.linspace(0, 1, n)
X, Y = np.meshgrid(u, u)
cmap = ListedColormap([S.GOLD_L, S.DEEP_BG])

for k, (ax, (ang, rho)) in enumerate(zip(axes.ravel(), cases)):
    t = np.radians(ang)
    F = (X - 0.5) * np.cos(t) + (Y - 0.5) * np.sin(t) - rho
    ax.imshow((F > 0).astype(float), extent=(0, 1, 0, 1), origin="lower",
              cmap=cmap, vmin=0, vmax=1, interpolation="nearest", zorder=1)
    ax.contour(X, Y, F, levels=[0], colors=[S.INK], linewidths=1.0, zorder=3)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_color(S.GRAY)
        sp.set_linewidth(0.8)
    ax.text(0.5, -0.02, "角度 %d°　偏移 %+.2f" % (ang, rho), transform=ax.transAxes,
            ha="center", va="top", fontsize=8.2, color=S.INK)

S.save(fig, "pro", "ch12", "fig12-3.png")
