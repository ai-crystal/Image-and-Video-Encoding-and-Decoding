# -*- coding: utf-8 -*-
"""图 1-2 率失真函数的凸性与时间共享（高斯信源 sigma=1，公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt


def R(D):
    return 0.5 * np.log2(1.0 / D)


fig, ax = S.canvas(6.4, 3.7)

D = np.linspace(0.02, 0.95, 500)
ax.plot(D, R(D), color=S.DEEP, lw=2.0, label=r"$R(D)=\frac{1}{2}\log_2(1/D)$")

D1, D2 = 0.05, 0.40
R1, R2 = R(D1), R(D2)
Dm = 0.5 * (D1 + D2)
Rm_chord = 0.5 * (R1 + R2)
Rm_curve = R(Dm)

# 弦（时间共享得到的点都在弦上）
ax.plot([D1, D2], [R1, R2], color=S.GOLD, lw=1.4, ls="--",
        label=r"时间共享：弦 $\lambda R_1+(1-\lambda)R_2$")

# 两个端点与中点
ax.plot([D1, D2], [R1, R2], "o", ms=5.5, color=S.GOLD, zorder=6,
        markeredgecolor="white", markeredgewidth=0.8)
ax.plot([Dm], [Rm_chord], "o", ms=5.5, color=S.GOLD, zorder=6,
        markeredgecolor="white", markeredgewidth=0.8)
ax.plot([Dm], [Rm_curve], "o", ms=5.5, color=S.DEEP, zorder=6,
        markeredgecolor="white", markeredgewidth=0.8)
ax.plot([Dm, Dm], [Rm_curve, Rm_chord], color=S.RED, lw=1.1, ls=":")

ax.annotate("弦上点 (0.225, 1.41)", xy=(Dm, Rm_chord), xytext=(0.285, 1.80),
            fontsize=10.2, color=S.GOLD, va="center",
            arrowprops=dict(arrowstyle="-", color=S.GOLD, lw=0.8))
ax.annotate("曲线上点 (0.225, 1.08)", xy=(Dm, Rm_curve), xytext=(0.255, 0.47),
            fontsize=10.2, color=S.DEEP, va="center",
            arrowprops=dict(arrowstyle="-", color=S.DEEP_L, lw=0.8))
ax.annotate("相差 0.33 bit", xy=(Dm + 0.005, 0.5 * (Rm_chord + Rm_curve) + 0.07),
            xytext=(0.30, 1.34), fontsize=10.2, color=S.RED, va="center",
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.8,
                            mutation_scale=8))

ax.axhline(0, color=S.GRAY, lw=0.5)
ax.set_xlim(0.0, 0.62)
ax.set_ylim(0.0, 2.45)
ax.set_xlabel("失真 $D$")
ax.set_ylabel("码率 $R(D)$（bit/符号）")
ax.legend(loc="upper right", frameon=True, framealpha=0.95, edgecolor=S.LGRAY,
          fontsize=10.0, borderpad=0.5)

S.save(fig, "pro", "ch01", "fig01-2.png")
