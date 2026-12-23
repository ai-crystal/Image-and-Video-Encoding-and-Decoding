# -*- coding: utf-8 -*-
"""图 6-1 RD 平面上的候选点、下凸包与拉格朗日乘子对应的支撑线。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt


def candidates():
    """一组示意候选点：D = 4 * 2^{-1.5 R} 加一处小扰动，让部分点离开凸包。"""
    R = np.array([0.30 + 0.25 * i for i in range(9)])
    D = 4 * 2 ** (-1.5 * R) * (1 + 0.12 * np.sin(2.3 * np.arange(9)))
    return R, D


def lower_hull(R, D):
    pts = sorted(zip(R, D))
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            cross = (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)
            if cross <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return np.array(hull)


R, D = candidates()
hull = lower_hull(R, D)
lam = 0.8
# 支撑点：使 D + lam * R 最小的候选点
k = int(np.argmin(D + lam * R))
Rk, Dk = R[k], D[k]

fig, ax = S.canvas(6.4, 3.5)
ax.plot(R, D, "o", ms=6, mfc="white", mec=S.GRAY, mew=1.2, zorder=4,
        label="候选编码方案 $(R_i,D_i)$")
ax.plot(hull[:, 0], hull[:, 1], color=S.DEEP, lw=1.6, zorder=3, label="下凸包")
ax.plot(hull[:, 0], hull[:, 1], "o", ms=5.5, color=S.DEEP, zorder=5)

r = np.linspace(0.05, 2.55, 50)
ax.plot(r, (Dk + lam * Rk) - lam * r, color=S.GOLD, lw=1.5, ls="--", zorder=2,
        label="支撑线 $D+\\lambda R$ 为常数，$\\lambda=0.8$")
ax.plot([Rk], [Dk], "o", ms=9, mfc="none", mec=S.GOLD, mew=1.6, zorder=6)
ax.annotate("最优解\n$(%.2f,\\,%.3f)$" % (Rk, Dk), xy=(Rk, Dk), xytext=(Rk + 0.16, Dk + 0.72),
            fontsize=9.2, color=S.GOLD, ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.9, mutation_scale=8,
                            shrinkA=2, shrinkB=3))

# 被凸包支配的点
kd = int(np.argmin(np.abs(R - 1.30)))
ax.annotate("凸包上方的点\n被支配", xy=(R[kd], D[kd]), xytext=(0.16, 0.92),
            fontsize=9.2, color=S.GRAY, ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8, mutation_scale=8,
                            shrinkA=2, shrinkB=3))

ax.set_xlim(0.1, 2.6)
ax.set_ylim(0.2, 3.2)
ax.set_xlabel("码率 $R$（bit）")
ax.set_ylabel("失真 $D$")
ax.legend(loc="upper right", frameon=False, fontsize=9.0, handlelength=1.8,
          bbox_to_anchor=(1.0, 1.0))
S.save(fig, "pro", "ch06", "fig06-1.png")
