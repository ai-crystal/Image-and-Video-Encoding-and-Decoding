# -*- coding: utf-8 -*-
"""图 3-3 标量量化与格型量化的几何：Z^2 的正方形胞与 A2 的六边形胞。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def cell_poly(ax, center, verts, fc=S.DEEP_BG, ec=S.DEEP_L, lw=0.7):
    p = Polygon(center + np.asarray(verts), closed=True, facecolor=fc,
                edgecolor=ec, linewidth=lw, zorder=2)
    ax.add_patch(p)


def main():
    S.setup()
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.5))
    fig.subplots_adjust(left=0.015, right=0.985, top=0.975, bottom=0.025, wspace=0.06)

    # 左：Z^2，胞为边长 1 的正方形
    ax = axes[0]
    sq = np.array([(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)])
    pts = []
    for i in range(-2, 3):
        for j in range(-2, 3):
            cell_poly(ax, np.array([i, j], float), sq)
            pts.append((i, j))
    pts = np.array(pts, float)
    ax.plot(pts[:, 0], pts[:, 1], "o", ms=3.6, color=S.DEEP, zorder=5)
    ax.annotate("", xy=(0.0, 0.0), xytext=(0.36, 0.30),
                arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=1.0,
                                mutation_scale=9, shrinkA=2, shrinkB=3))
    ax.plot([0.36], [0.30], "o", ms=5.2, color=S.RED, zorder=6)
    ax.set_xlim(-2.55, 2.55)
    ax.set_ylim(-3.05, 2.45)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0.0, -2.83, "正方形格 $Z^2$：$G=1/12$", ha="center", va="center",
            fontsize=8.8, color=S.INK)

    # 右：A2，六边形格，基 (1,0) 与 (1/2, sqrt(3)/2)
    ax = axes[1]
    hexv = np.array([(0.5, 0.2887), (0.0, 0.5774), (-0.5, 0.2887),
                     (-0.5, -0.2887), (0.0, -0.5774), (0.5, -0.2887)])
    a1 = np.array([1.0, 0.0])
    a2 = np.array([0.5, np.sqrt(3) / 2])
    centers = []
    for m in range(-3, 4):
        for n in range(-3, 5):
            c = m * a1 + n * a2
            if abs(c[0]) <= 2.65 and abs(c[1]) <= 1.45:
                centers.append(c)
    for c in centers:
        cell_poly(ax, c, hexv)
    centers = np.array(centers)
    ax.plot(centers[:, 0], centers[:, 1], "o", ms=3.6, color=S.DEEP, zorder=5)
    ax.annotate("", xy=(0.0, 0.0), xytext=(0.32, 0.22),
                arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=1.0,
                                mutation_scale=9, shrinkA=2, shrinkB=3))
    ax.plot([0.32], [0.22], "o", ms=5.2, color=S.RED, zorder=6)
    ax.set_xlim(-2.05, 2.10)
    ax.set_ylim(-2.64, 1.62)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0.0, -2.10, "六边形格 $A_2$，相对 $Z^k$ 增益 0.17 dB", ha="center",
            va="center", fontsize=8.6, color=S.INK)
    ax.text(0.0, -2.43, "$G=5/(36\\sqrt{3})\\approx0.0802$", ha="center",
            va="center", fontsize=8.6, color=S.GRAY)

    S.save(fig, "pro", "ch03", "fig03-3.png")


main()
