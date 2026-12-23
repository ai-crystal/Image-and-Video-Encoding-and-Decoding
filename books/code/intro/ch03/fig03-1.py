# -*- coding: utf-8 -*-
"""图 3-1　对比度敏感度函数（CSF）的 Mannos–Sakrison 近似曲线。

S(f) = 2.6 (0.0192 + 0.114 f) exp[-(0.114 f)^1.1]，f 的单位为周期/度。
该式是 1974 年 Mannos 与 Sakrison 给出的近似，峰值在约 8 周期/度，归一化为约 1。
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def csf(f):
    return 2.6 * (0.0192 + 0.114 * f) * np.exp(-((0.114 * f) ** 1.1))


f = np.logspace(np.log10(0.5), np.log10(60), 600)
fig, ax = S.canvas(6.4, 3.3)
ax.loglog(f, csf(f), color=S.DEEP, lw=1.8)
ax.axhline(0.1, color=S.GOLD, lw=0.9, ls="--")
ax.text(0.56, 0.108, "峰值的 10%", fontsize=8.4, color=S.GOLD, va="bottom")

fp = 7.89
ax.plot([fp], [csf(fp)], "o", ms=5.5, color=S.RED, zorder=5)
ax.annotate("峰值约 8 周期/度，敏感度 0.98", xy=(7.3, 1.0),
            xytext=(0.58, 1.62), fontsize=8.6, color=S.INK, va="top",
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8,
                            mutation_scale=8, shrinkB=2))
ax.axvline(28.5, color=S.TEAL, lw=0.9, ls=":")
ax.text(1.15, 0.0052, "点线：1080p 屏幕在 3 倍画面高度处观看，\n最高空间频率约 28 周期/度",
        fontsize=8.2, color=S.TEAL, ha="left", va="bottom", linespacing=1.4)

ax.set_xlim(0.5, 60)
ax.set_ylim(0.004, 2.0)
ax.set_xticks([0.5, 1, 2, 5, 10, 20, 50])
ax.set_xticklabels(["0.5", "1", "2", "5", "10", "20", "50"])
ax.set_yticks([0.01, 0.03, 0.1, 0.3, 1.0])
ax.set_yticklabels(["0.01", "0.03", "0.1", "0.3", "1.0"])
ax.set_xlabel("空间频率 $f$（周期/度，对数刻度）")
ax.set_ylabel("相对敏感度 $S(f)$")
fig.subplots_adjust(left=0.105, right=0.975, top=0.96, bottom=0.16)
S.save(fig, "intro", "ch03", "fig03-1.png")
for v in [2, 5, 10, 20, 30, 40, 50]:
    print(v, round(float(csf(v)), 4))
