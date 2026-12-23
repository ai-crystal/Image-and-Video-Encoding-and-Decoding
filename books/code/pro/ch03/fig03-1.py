# -*- coding: utf-8 -*-
"""图 3-1 标准正态分布下的 Lloyd-Max 量化器：1 bit 与 2 bit 的边界、电平。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.stats import norm


def lloyd_max(N, iters=300):
    """式 (10)(11) 的交替迭代：先按分位点给边界，再算质心、更新边界。"""
    b = np.r_[-np.inf, norm.ppf(np.arange(1, N) / N), np.inf]
    for _ in range(iters):
        prob = np.diff(norm.cdf(b))        # 各区间概率
        mom1 = -np.diff(norm.pdf(b))       # 各区间 ∫ x p(x) dx
        y = mom1 / prob                    # 式 (10)：质心条件
        b[1:-1] = 0.5 * (y[:-1] + y[1:])   # 式 (11)：最近邻条件
    return y, b[1:-1]


def main():
    S.setup()
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 4.35))
    fig.subplots_adjust(left=0.095, right=0.985, top=0.865, bottom=0.085, hspace=0.40)
    x = np.linspace(-3.3, 3.3, 600)
    for ax, bits, N in zip(axes, (1, 2), (2, 4)):
        y, b = lloyd_max(N)
        ax.fill_between(x, norm.pdf(x), color=S.DEEP_BG, zorder=1)
        ax.plot(x, norm.pdf(x), color=S.DEEP, lw=1.6, zorder=3)
        for bi in b:
            ax.plot([bi, bi], [0, norm.pdf(bi)], color=S.GOLD, lw=1.1,
                    ls=(0, (3.5, 2.5)), zorder=4)
            ax.text(bi, 0.448, "%.3f" % bi, ha="center", va="bottom",
                    fontsize=8.4, color=S.GOLD)
        for yi in y:
            ax.plot([yi], [0], "o", ms=5.0, color=S.TEAL, zorder=6, clip_on=False)
            ax.text(yi, -0.052, "%.3f" % yi, ha="center", va="top",
                    fontsize=8.4, color=S.TEAL)
        ax.axhline(0, color=S.GRAY, lw=0.7, zorder=2)
        ax.set_xlim(-3.3, 3.3)
        ax.set_ylim(-0.135, 0.50)
        ax.set_xticks([])
        ax.grid(False)
        for sp in ("bottom",):
            ax.spines[sp].set_visible(False)
        ax.set_yticks([0, 0.1, 0.2, 0.3])
        ax.set_axisbelow(True)
        ax.yaxis.grid(True, color=S.LGRAY, lw=0.5, alpha=0.7)
        ax.set_ylabel("$p(x)$", labelpad=2)
        ax.margins(x=0)
        ax.text(0.015, 0.95, "%d bit，%d 个电平" % (bits, N), transform=ax.transAxes,
                fontsize=9.2, color=S.INK, ha="left", va="top")
        ax.text(-3.26, -0.052, "重建电平", fontsize=8.2, color=S.GRAY,
                ha="left", va="top")

    handles = [
        Line2D([], [], color=S.DEEP, lw=1.6, label="概率密度 $p(x)$"),
        Line2D([], [], color=S.GOLD, lw=1.1, ls=(0, (3.5, 2.5)), label="判定边界 $b_i$"),
        Line2D([], [], color=S.TEAL, marker="o", ls="none", ms=5.0, label="重建电平 $y_i$"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.995),
               ncol=3, frameon=False, fontsize=8.8, handlelength=1.8,
               columnspacing=1.4, handletextpad=0.5)
    S.save(fig, "pro", "ch03", "fig03-1.png")


main()
