# -*- coding: utf-8 -*-
"""图 4-3　两条模型率失真曲线与 BD-rate 面积（示意，不是实测数据）。

模型：PSNR_A(R) = 32.8 + 2.9 log2(R)，PSNR_B(R) = 34.2 + 3.1 log2(R)，R 单位 Mbit/s。
BD-rate 按 Bjøntegaard 2001 年的做法：把 log10(R) 对 PSNR 做三次多项式拟合，
在共同 PSNR 区间上积分两条曲线的 log10(R) 之差，再换算成码率百分比。
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def psnr_a(r):
    return 32.8 + 2.9 * np.log2(r)


def psnr_b(r):
    return 34.2 + 3.1 * np.log2(r)


def rate_of(p, a, b):
    return 2.0 ** ((p - a) / b)


# BD-rate：在共同的 PSNR 区间上积分
p_lo = max(psnr_a(1.0), psnr_b(1.0))
p_hi = min(psnr_a(8.0), psnr_b(8.0))
p = np.linspace(p_lo, p_hi, 2000)
dlog = np.log10(rate_of(p, 34.2, 3.1)) - np.log10(rate_of(p, 32.8, 2.9))
avg = np.trapezoid(dlog, p) / (p_hi - p_lo)
bdrate = (10 ** avg - 1) * 100

fig, ax = S.canvas(6.4, 3.4)
r = np.logspace(np.log10(0.85), np.log10(10), 300)
ax.plot(r, psnr_a(r), color=S.DEEP, lw=1.7)
ax.plot(r, psnr_b(r), color=S.GOLD, lw=1.7)
pts = np.array([1.0, 2.0, 4.0, 8.0])
ax.plot(pts, psnr_a(pts), "o", ms=4.6, color=S.DEEP)
ax.plot(pts, psnr_b(pts), "s", ms=4.4, color=S.GOLD)

ax.fill_betweenx(p, rate_of(p, 34.2, 3.1), rate_of(p, 32.8, 2.9),
                 color=S.GOLD_L, alpha=0.55, lw=0)
ax.legend(handles=[plt.Line2D([], [], color=S.DEEP, lw=1.7, label="编码器 A"),
                   plt.Line2D([], [], color=S.GOLD, lw=1.7, label="编码器 B"),
                   Patch(facecolor=S.GOLD_L, alpha=0.8, edgecolor="none",
                         label="BD-rate 面积：%.1f%%" % bdrate)],
          loc="lower right", fontsize=8.8, frameon=False, handlelength=1.8)
ax.set_xscale("log")
ax.set_xlim(0.85, 10)
ax.set_ylim(31.5, 44.5)
ax.set_xticks([1, 2, 4, 8])
ax.set_xticklabels(["1", "2", "4", "8"])
ax.set_xlabel("码率 $R$（Mbit/s，对数刻度）")
ax.set_ylabel("PSNR（dB）")
fig.subplots_adjust(left=0.10, right=0.975, top=0.96, bottom=0.155)
S.save(fig, "intro", "ch04", "fig04-3.png")
print("共同 PSNR 区间 %.2f ~ %.2f，BD-rate = %.2f%%" % (p_lo, p_hi, bdrate))
