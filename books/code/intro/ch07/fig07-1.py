# -*- coding: utf-8 -*-
"""图 7-1　均匀量化器的输入输出阶梯与死区量化器。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

D = 16.0
x = np.linspace(-48, 48, 4801)
q_mid = D * np.floor(x / D + 0.5)                 # 中升型，舍入偏移 1/2
q_dz = D * np.sign(x) * np.floor(np.abs(x) / D + 1.0 / 3.0)   # 死区，偏移 1/3

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.2))
fig.subplots_adjust(left=0.085, right=0.98, top=0.96, bottom=0.16, wspace=0.22)

for ax in axes:
    ax.plot([-48, 48], [-48, 48], color=S.GRAY, lw=0.8, ls=(0, (4, 2)), zorder=1)
    ax.set_xlim(-48, 48)
    ax.set_ylim(-48, 48)
    ax.set_xticks([-48, -24, 0, 24, 48])
    ax.set_yticks([-48, -24, 0, 24, 48])
    ax.set_xlabel("输入 $x$")
    ax.set_ylabel("重建值 $Q(x)$")
    ax.set_aspect("equal")

ax = axes[0]
ax.plot(x, q_mid, color=S.DEEP, lw=1.5, drawstyle="steps-mid", label="量化器输出")
ax.annotate("", xy=(32, -40), xytext=(16, -40),
            arrowprops=dict(arrowstyle="<->", color=S.GOLD, lw=1.0))
ax.text(24, -37, r"$\Delta=16$", ha="center", va="bottom", fontsize=9.8, color=S.GOLD)
ax.text(0.04, 0.94, "（a）中升型均匀量化器", transform=ax.transAxes, ha="left", va="top",
        fontsize=9.4, color=S.INK)
ax.legend(loc="lower right", frameon=True, framealpha=0.95, edgecolor=S.LGRAY,
          fontsize=9.2, handlelength=1.6)

ax = axes[1]
ax.axvspan(-2 * D / 3, 2 * D / 3, color=S.GOLD_L, alpha=0.55, zorder=0, lw=0)
ax.plot(x, q_dz, color=S.DEEP, lw=1.5, drawstyle="steps-mid")
ax.annotate("", xy=(2 * D / 3, 19), xytext=(-2 * D / 3, 19),
            arrowprops=dict(arrowstyle="<->", color=S.RED, lw=1.0))
ax.text(0, 21, r"零区间宽 $4\Delta/3$", ha="center", va="bottom", fontsize=9.4, color=S.RED)
ax.text(0.04, 0.94, "（b）带死区的量化器（偏移 1/3）", transform=ax.transAxes, ha="left",
        va="top", fontsize=9.4, color=S.INK)

S.save(fig, "intro", "ch07", "fig07-1.png")
