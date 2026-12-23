# -*- coding: utf-8 -*-
"""图 6-2 不同 lambda 下 J = D + lambda R 的最小点（候选点与图 6-1 相同）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

R = np.array([0.30 + 0.25 * i for i in range(9)])
D = 4 * 2 ** (-1.5 * R) * (1 + 0.12 * np.sin(2.3 * np.arange(9)))

lam = np.linspace(0.0, 3.0, 600)
J = D[:, None] + R[:, None] * lam[None, :]
best = np.argmin(J, axis=0)
env = J.min(axis=0)

fig, ax = S.canvas(6.4, 3.5)
for i in range(len(R)):
    ax.plot(lam, J[i], color=S.LGRAY, lw=0.9, zorder=1)
ax.plot(lam, env, color=S.DEEP, lw=2.2, zorder=4, label="下包络 $\\min_i(D_i+\\lambda R_i)$")

# 各段对应的候选点，在段中点标注
segs = []
start = 0
for j in range(1, len(lam)):
    if best[j] != best[start]:
        segs.append((start, j - 1, best[start]))
        start = j
segs.append((start, len(lam) - 1, best[start]))
for a, b, i in segs:
    if b - a < 8:
        continue
    m = (a + b) // 2
    ax.plot([lam[m]], [env[m]], "o", ms=5, color=S.GOLD, zorder=6)
    ax.text(min(lam[m], 2.70), env[m] + 0.28, "$R=%.2f$" % R[i], fontsize=9.0, color=S.GOLD,
            ha="center", va="bottom", zorder=6)

# 切换点：相邻段边界处的 lambda 即凸包斜率的绝对值
for a, b, i in segs[:-1]:
    ax.axvline(lam[b + 1], color=S.GRAY, lw=0.7, ls=(0, (3, 3)), zorder=0)

ax.set_xlim(0, 3.0)
ax.set_ylim(0, 7.6)
ax.set_xlabel("拉格朗日乘子 $\\lambda$")
ax.set_ylabel("代价 $J_i=D_i+\\lambda R_i$")
ax.legend(loc="upper left", frameon=False, fontsize=9.2, handlelength=1.8)
S.save(fig, "pro", "ch06", "fig06-2.png")
