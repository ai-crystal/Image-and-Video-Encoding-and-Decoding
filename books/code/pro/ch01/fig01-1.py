# -*- coding: utf-8 -*-
"""图 1-1 三种信源的率失真曲线（公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt


def Hb(p):
    return -p * np.log2(p) - (1 - p) * np.log2(1 - p)


fig, ax = S.canvas(6.4, 3.9)

# 二元信源 p=0.11：R = H(0.11) - H(D), 0<=D<=0.11
D1 = np.linspace(1e-4, 0.11, 400)
ax.plot(D1, Hb(0.11) - Hb(D1), color=S.TEAL, lw=1.7,
        label=r"二元信源 $p=0.11$:  $R(D)=H(0.11)-H(D)$")

# 二元对称信源：R = 1 - H(D), D in (0, 0.5]
D2 = np.linspace(1e-3, 0.5, 500)
ax.plot(D2, 1 - Hb(D2), color=S.GOLD, lw=1.7,
        label=r"二元对称信源:  $R(D)=1-H(D)$")

# 高斯信源 sigma^2=1：R = 0.5*log2(1/D)
D3 = np.logspace(-3, 0, 600)
ax.plot(D3, 0.5 * np.log2(1 / D3), color=S.DEEP, lw=1.9,
        label=r"高斯信源 $\sigma^2=1$:  $R(D)=\frac{1}{2}\log_2(1/D)$")

# 高斯信源上的两个工作点
for d, r, txt, tx, ty in [(0.0625, 2.0, "D=1/16, R=2 bit", 0.0112, 1.66),
                          (1 / 256, 4.0, "D=1/256, R=4 bit", 0.00112, 3.62)]:
    ax.plot([d], [r], "o", ms=5.2, color=S.DEEP, zorder=6,
            markeredgecolor="white", markeredgewidth=0.8)
    ax.annotate(txt, xy=(d, r), xytext=(tx, ty), fontsize=10.5,
                color=S.DEEP, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=S.DEEP_L, lw=0.8))

ax.set_xscale("log")
ax.set_xlim(1e-3, 1.0)
ax.set_ylim(0, 5.2)
ax.set_xlabel("失真 $D$（对数刻度）")
ax.set_ylabel("码率 $R(D)$（bit/符号）")
ax.set_yticks([0, 1, 2, 3, 4, 5])
ax.legend(loc="upper right", frameon=True, framealpha=0.95, edgecolor=S.LGRAY,
          fontsize=10.0, borderpad=0.55, handlelength=1.6)

S.save(fig, "pro", "ch01", "fig01-1.png")
