# -*- coding: utf-8 -*-
"""图 11-2  VVC 的 PDPC 权重随距离的衰减（按标准中的移位公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S


def w(d, nscale):
    """PDPC 权重：w = 32 >> ((2d) >> nScale)，d 为到参考边的距离。"""
    return 32 >> ((2 * d) >> nscale)


d = np.arange(0, 8)
S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 3.0),
                               gridspec_kw={"width_ratios": [1.0, 1.0], "wspace": 0.42})

for ns, col, mk in [(0, S.DEEP, "o"), (1, S.GOLD, "s"), (2, S.TEAL, "^")]:
    v = np.array([w(int(t), ns) for t in d])
    ax1.step(np.append(d, 8) - 0.5, np.append(v, v[-1]), where="post", color=col, lw=1.3)
    ax1.plot(d, v, mk, color=col, ms=4.2, label="nScale = %d" % ns)
ax1.set_xlim(-0.7, 7.9)
ax1.set_ylim(-1, 36)
ax1.set_xticks(d)
ax1.set_xlabel("到参考边的距离 d")
ax1.set_ylabel("权重 w")
ax1.legend(frameon=False, loc="upper right", bbox_to_anchor=(0.99, 0.80),
           fontsize=9.0, handlelength=1.4)
ax1.text(0.0, 1.03, "(a) 三种 nScale 下的权重序列", transform=ax1.transAxes,
         ha="left", va="bottom", fontsize=8.6)

# (b) nScale = 1 时，8x8 块上“原预测值”的权重 (64 - wL - wT)/64
n = 8
ii = np.arange(n)
wl = np.array([w(int(t), 1) for t in ii], dtype=float)
coef = (64.0 - wl[:, None] - wl[None, :]) / 64.0
im = ax2.imshow(coef, cmap="YlGnBu", vmin=0, vmax=1, origin="upper")
ax2.set_xticks(range(n))
ax2.set_yticks(range(n))
ax2.set_xlabel("列 x")
ax2.set_ylabel("行 y")
ax2.grid(False)
for yy in range(n):
    for xx in range(n):
        ax2.text(xx, yy, "%.2f" % coef[yy, xx], ha="center", va="center",
                 fontsize=8.0, color="white" if coef[yy, xx] > 0.62 else S.INK)
cb = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.03)
cb.ax.tick_params(labelsize=8.0)
ax2.text(0.0, 1.03, "(b) 原预测值的权重（nScale = 1）", transform=ax2.transAxes,
         ha="left", va="bottom", fontsize=8.6)

S.save(fig, "pro", "ch11", "fig11-2.png")
