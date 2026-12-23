# -*- coding: utf-8 -*-
"""图 20-2  条件高斯的离散化：连续密度与整数格点上的码长（由公式计算）。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.9))
fig.subplots_adjust(left=0.085, right=0.985, top=0.94, bottom=0.19, wspace=0.30)

sigmas = [0.5, 1.0, 1.5]
colors = [S.DEEP, S.GOLD, S.TEAL]

t = np.linspace(-4.5, 4.5, 1200)
for s, c in zip(sigmas, colors):
    ax1.plot(t, norm.pdf(t, 0.0, s), color=c, lw=1.6, label=r"$\sigma=%.1f$" % s)
ax1.axvline(0.5, color=S.GRAY, lw=0.8, ls=":")
ax1.axvline(-0.5, color=S.GRAY, lw=0.8, ls=":")
m = np.abs(t) <= 0.5
ax1.fill_between(t[m], 0, norm.pdf(t[m], 0.0, 1.0), color=S.GOLD_L, alpha=0.95,
                 zorder=0)
ax1.annotate("区间宽度为 1\n阴影面积即 $P(0)$", xy=(-0.42, 0.30),
             xytext=(-4.4, 0.80), fontsize=9.5, color=S.INK, va="center",
             ha="left", arrowprops=dict(arrowstyle="->", lw=0.6, color=S.GRAY))
ax1.set_xlim(-4.5, 4.5)
ax1.set_ylim(0, 0.95)
ax1.set_xlabel("$y$")
ax1.set_ylabel("概率密度")
ax1.legend(loc="upper right", fontsize=9.5, frameon=False)
ax1.set_title("(a) 条件高斯的密度", fontsize=10.5, color=S.INK)

ks = np.arange(-4, 5)
for s, c in zip(sigmas, colors):
    p = norm.cdf((ks + 0.5) / s) - norm.cdf((ks - 0.5) / s)
    p = np.maximum(p, 1e-16)
    L = -np.log2(p)
    L = np.where(L > 7.0, np.nan, L)
    ax2.plot(ks, L, marker="o", ms=4.2, lw=1.3, color=c,
             label=r"$\sigma=%.1f$" % s)
ax2.set_xlim(-4.5, 4.5)
ax2.set_ylim(0, 8.6)
ax2.set_xticks(ks)
ax2.set_xlabel("取整后的符号 $\\hat{y}_i$")
ax2.set_ylabel("码长 $-\\log_2 P(\\hat{y}_i)$（bit）")
ax2.legend(loc="upper center", fontsize=9.5, frameon=False, ncol=3,
           columnspacing=1.0, handlelength=1.4, borderaxespad=0.3)
ax2.set_title("(b) 各整数值上的码长", fontsize=10.5, color=S.INK)

S.save(fig, "pro", "ch20", "fig20-2.png")
