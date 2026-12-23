# -*- coding: utf-8 -*-
"""图 13-2  CABAC 的 64 个概率状态：pLPS 的几何分布与概率量化带来的冗余。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

# 64 个状态的标称概率：pLPS(s) = 0.5 * alpha^s，pLPS(63) = 0.01875
ALPHA = (0.01875 / 0.5) ** (1 / 63.0)
s = np.arange(64)
plps = 0.5 * ALPHA ** s


def excess(ph, p):
    """用概率 ph 编码 Bernoulli(p) 源时超出熵的码长（比特/符号）。"""
    return p * np.log2(p / ph) + (1 - p) * np.log2((1 - p) / (1 - ph))


pg = np.linspace(0.01875, 0.5, 4000)
red = np.array([max(0.0, np.min(excess(plps, q))) for q in pg])

print("max excess %.3f mbit, mean %.3f mbit" % (red.max() * 1000, red.mean() * 1000))

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.9),
                               gridspec_kw={"width_ratios": [1.0, 1.0], "wspace": 0.34})

ax1.semilogy(s, plps, color=S.DEEP, lw=1.5)
ax1.plot([0, 63], [0.5, 0.01875], "o", color=S.GOLD, ms=4.5)
ax1.annotate("状态 0：0.5", xy=(0, 0.5), xytext=(11, 0.42), fontsize=8.2, color=S.GOLD,
             arrowprops=dict(arrowstyle="-", color=S.GOLD, lw=0.7))
ax1.annotate("状态 63：0.01875", xy=(63, 0.01875), xytext=(24, 0.0125), fontsize=8.2,
             color=S.GOLD, arrowprops=dict(arrowstyle="-", color=S.GOLD, lw=0.7))
ax1.set_xlim(-2, 66)
ax1.set_ylim(0.008, 0.75)
ax1.set_xlabel("概率状态 s")
ax1.set_ylabel("$p_{\\mathrm{LPS}}(s)$")
ax1.text(0.0, 1.03, "(a) $p_{\\mathrm{LPS}}=0.5\\times0.949^{s}$", transform=ax1.transAxes,
         ha="left", va="bottom", fontsize=8.6)

ax2.plot(pg, red * 1000, color=S.TEAL, lw=1.1)
ax2.set_xlim(0, 0.5)
ax2.set_ylim(0, 0.62)
ax2.set_xlabel("真实概率 $p$")
ax2.set_ylabel("超出熵的码长（毫比特）")
ax2.text(0.0, 1.03, "(b) 最近的量化状态带来的冗余", transform=ax2.transAxes,
         ha="left", va="bottom", fontsize=8.6)

S.save(fig, "pro", "ch13", "fig13-2.png")
