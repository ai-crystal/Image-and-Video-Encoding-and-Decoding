# -*- coding: utf-8 -*-
"""图 19-2  等矩形投影的面积过采样因子与球带占比（由投影公式计算）。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.9))
fig.subplots_adjust(left=0.092, right=0.985, top=0.94, bottom=0.19, wspace=0.30)

d = np.linspace(0.0, 88.0, 600)
ax1.semilogy(d, 1.0 / np.cos(np.radians(d)) ** 2, color=S.DEEP, lw=1.7)
ax1.set_xlim(0, 88)
ax1.set_ylim(1, 400)
ax1.set_xticks([0, 20, 40, 60, 80])
ax1.set_xlabel(r"纬度 $\varphi$（度）")
ax1.set_ylabel(r"面积过采样因子 $1/\cos^2\varphi$")

for deg, tx, ty in [(60, 46, 1.45), (75, 47, 40)]:
    v = 1.0 / np.cos(np.radians(deg)) ** 2
    ax1.plot([deg], [v], "o", ms=4.2, color=S.GOLD, zorder=5)
    ax1.annotate("%d° 处为 %.1f" % (deg, v), xy=(deg, v), xytext=(tx, ty),
                 fontsize=10, color=S.INK,
                 arrowprops=dict(arrowstyle="-", lw=0.6, color=S.GRAY))

# 右图：球带在球面上的面积占比与在等矩形图上的行数占比
bands = [45, 60, 75]
erp = [1.0 - b / 90.0 for b in bands]
sph = [1.0 - np.sin(np.radians(b)) for b in bands]
x = np.arange(len(bands))
ax2.bar(x - 0.18, np.array(erp) * 100, width=0.34, color=S.DEEP_L,
        label="等矩形图行数占比")
ax2.bar(x + 0.18, np.array(sph) * 100, width=0.34, color=S.GOLD,
        label="球面面积占比")
for i in range(len(bands)):
    ax2.text(x[i] - 0.18, erp[i] * 100 + 1.6, "%.1f" % (erp[i] * 100),
             ha="center", va="bottom", fontsize=9.5, color=S.INK)
    ax2.text(x[i] + 0.18, sph[i] * 100 + 1.6, "%.1f" % (sph[i] * 100),
             ha="center", va="bottom", fontsize=9.5, color=S.INK)
ax2.set_xticks(x)
ax2.set_xticklabels([r"$|\varphi|\geq 45^\circ$", r"$|\varphi|\geq 60^\circ$",
                     r"$|\varphi|\geq 75^\circ$"])
ax2.set_ylim(0, 68)
ax2.set_ylabel("占比（%）")
ax2.legend(loc="upper right", fontsize=9, frameon=False)

S.save(fig, "pro", "ch19", "fig19-2.png")
