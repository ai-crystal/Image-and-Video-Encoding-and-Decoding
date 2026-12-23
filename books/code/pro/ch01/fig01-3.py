# -*- coding: utf-8 -*-
"""图 1-3 高斯信源：香农下界与高码率标量量化近似的 SNR 对比（公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

C = 10 * np.log10(2)                       # 每比特 6.02 dB
gap = 10 * np.log10(np.pi * np.e / 6.0)    # 1.53 dB

fig, ax = S.canvas(6.4, 3.8)

Rs = np.linspace(0.5, 6.0, 200)
snr_sh = C * Rs
snr_sq = C * Rs - gap
ax.fill_between(Rs, snr_sq, snr_sh, color=S.GOLD_L, alpha=0.6, lw=0)
ax.plot(Rs, snr_sh, color=S.DEEP, lw=2.0, label="香农下界  式 (9)")
ax.plot(Rs, snr_sq, color=S.TEAL, lw=1.8, ls="--",
        label="高码率标量量化近似  式 (18)")

# R=2 与 R=4 处的两对工作点
for r in (2.0, 4.0):
    ax.plot([r, r], [C * r - gap, C * r], color=S.GRAY, lw=0.8, ls=":")
    ax.plot([r], [C * r], "o", ms=5.2, color=S.DEEP, zorder=6,
            markeredgecolor="white", markeredgewidth=0.8)
    ax.plot([r], [C * r - gap], "o", ms=5.2, color=S.TEAL, zorder=6,
            markeredgecolor="white", markeredgewidth=0.8)
ax.text(2.0, 12.9, "R=2：12.04 dB", fontsize=10.2, color=S.DEEP, ha="center")
ax.text(2.0, 8.0, "10.51 dB", fontsize=10.2, color=S.TEAL, ha="center")
ax.text(4.0, 25.6, "R=4：24.08 dB", fontsize=10.2, color=S.DEEP, ha="center")
ax.text(4.0, 20.6, "22.55 dB", fontsize=10.2, color=S.TEAL, ha="center")

# 间距示意：用一条短的双向箭头标在 R=5.0 处
ax.annotate("", xy=(5.4, C * 5.4), xytext=(5.4, C * 5.4 - gap),
            arrowprops=dict(arrowstyle="<->", color=S.GOLD, lw=1.0,
                            shrinkA=0, shrinkB=0, mutation_scale=8))

ax.text(2.95, 5.4,
        "阴影带：两条直线的竖直间距为 1.53 dB（即 0.2546 bit/样本）\n"
        "两条直线斜率相同：码率每增加 1 bit，SNR 增加 6.02 dB",
        fontsize=10.2, color=S.INK, va="center", ha="left", linespacing=1.6)

ax.set_xlim(0.5, 6.0)
ax.set_ylim(0, 38)
ax.set_xlabel("码率 $R$（bit/样本）")
ax.set_ylabel("SNR $=10\\log_{10}(\\sigma^2/D)$（dB）")
ax.legend(loc="upper left", frameon=True, framealpha=0.95, edgecolor=S.LGRAY,
          fontsize=10.0, borderpad=0.5)

S.save(fig, "pro", "ch01", "fig01-3.png")
