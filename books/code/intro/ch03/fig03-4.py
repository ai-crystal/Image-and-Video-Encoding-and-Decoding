# -*- coding: utf-8 -*-
"""图 3-4　掩蔽音抬高听阈的示意（仿真示意，非测量数据）。

模型：
  安静听阈   A(f) = 3.64 (f/kHz)^-0.8 - 6.5 exp(-0.6 (f/kHz - 3.3)^2) + 1e-3 (f/kHz)^4
             （Terhardt 1979 的近似式，约在 20 Hz ~ 15 kHz 内有效）
  掩蔽扩展   SF(dz) = 15.81 + 7.5 (dz + 0.474) - 17.5 sqrt(1 + (dz + 0.474)^2)  dB
             （Schroeder、Atal 与 Hall 1979 的解析近似，dz 为巴克刻度差）
  掩蔽阈值   M(f) = L_m + SF(z(f) - z(f_m))，L_m = 60 dB SPL，f_m = 1 kHz
  巴克刻度   z(f) = 13 arctan(0.00076 f) + 3.5 arctan((f/7500)^2)
  总阈值     T(f) = max(A(f), M(f))，阴影为 T(f) 与 A(f) 之间（被掩蔽的区域）
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def bark(f):
    return 13.0 * np.arctan(0.00076 * f) + 3.5 * np.arctan((f / 7500.0) ** 2)


def spread(dz):
    return 15.81 + 7.5 * (dz + 0.474) - 17.5 * np.sqrt(1.0 + (dz + 0.474) ** 2)


def quiet(f):
    fk = f / 1000.0
    return 3.64 * fk ** -0.8 - 6.5 * np.exp(-0.6 * (fk - 3.3) ** 2) + 1e-3 * fk ** 4


fm, Lm = 1000.0, 60.0
f = np.geomspace(20.0, 20000.0, 2000)
A = quiet(f)
M = Lm + spread(bark(f) - bark(fm))

fig, ax = S.canvas(6.4, 3.3)
ax.fill_between(f, A, M, where=M > A, color=S.DEEP_XL, alpha=0.95, lw=0,
                label="掩蔽后听不见的区域")
ax.plot(f, A, color=S.GRAY, lw=1.5, ls=":", label="绝对听阈（安静时）", zorder=4)
ax.plot(f, M, color=S.DEEP, lw=1.8, ls="-", label="掩蔽阈值（掩蔽音 1 kHz，60 dB）",
        zorder=5)
ax.plot([fm], [Lm], "o", ms=5.6, color=S.RED, zorder=6,
        label="掩蔽音 1 kHz，60 dB SPL")

ax.set_xscale("log")
ax.set_xlim(20, 20000)
ax.set_ylim(-10, 106)
ax.set_xticks([20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000])
ax.set_xticklabels(["20", "50", "100", "200", "500", "1k", "2k", "5k", "10k", "20k"])
ax.set_xlabel("频率（Hz，对数刻度）")
ax.set_ylabel("声压级（dB SPL）")

ax.text(1540, 66, "1 kHz 处听阈从约 3 dB 抬到 60 dB", fontsize=8.4, color=S.INK,
        ha="left", va="center")
ax.annotate("", xy=(1060, 60.4), xytext=(1500, 62.5),
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8,
                            mutation_scale=8, shrinkA=2, shrinkB=2))

leg = ax.legend(loc="upper center", bbox_to_anchor=(0.44, 1.0), fontsize=8.0,
                frameon=True, handlelength=1.8, borderpad=0.45, labelspacing=0.35)
leg.get_frame().set_facecolor("white")
leg.get_frame().set_edgecolor(S.LGRAY)
leg.get_frame().set_alpha(0.96)

fig.subplots_adjust(left=0.10, right=0.975, top=0.965, bottom=0.155)
S.save(fig, "intro", "ch03", "fig03-4.png")

for ff in [20, 100, 1000, 2000, 2950, 15000]:
    print(ff, round(float(quiet(ff)), 2), round(float(Lm + spread(bark(ff) - bark(fm))), 2))
