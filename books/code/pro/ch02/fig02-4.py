# -*- coding: utf-8 -*-
"""图 2-4 相邻两帧 MDCT 窗平方叠加为 1（N=16 正弦窗，由式 (14) 计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

N = 16
n2 = np.arange(2 * N)
w = np.sin(np.pi / (2 * N) * (n2 + 0.5))       # 正弦窗，长度 2N

t = np.arange(3 * N)                            # 以帧 m 的起点为 0 的样值序号
a = np.where(t < 2 * N, w[np.minimum(t, 2 * N - 1)] ** 2, np.nan)          # 帧 m
b = np.where(t >= N, w[np.maximum(t - N, 0)] ** 2, np.nan)                 # 帧 m+1
tot = np.where((t >= N) & (t < 2 * N), a + b, np.nan)

print("窗条件最大偏差", np.max(np.abs(w[:N] ** 2 + w[N:] ** 2 - 1)))
print("重叠区叠加最大值", np.nanmax(np.abs(tot - 1)))

fig, ax = S.canvas(6.4, 3.3)
ax.axvspan(N, 2 * N - 1, color=S.GOLD_L, alpha=0.42, lw=0, zorder=0)

ax.plot(t, a, color=S.DEEP, lw=2.4, label="帧 m：$w_{n+N}^2$", zorder=3)
ax.plot(t, b, color=S.GOLD, lw=2.0, ls=(0, (5.0, 2.0)), label="帧 m+1：$w_n^2$", zorder=4)
ax.plot(t, tot, color=S.RED, lw=1.8, label="两者之和", zorder=5)
ax.axhline(0.5, color=S.GRAY, lw=0.7, ls=":", zorder=1)

ax.set_xlim(-0.6, 3 * N - 0.4)
ax.set_ylim(0.0, 1.38)
ax.set_xticks([0, N, 2 * N - 1, 3 * N - 1])
ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
ax.set_xlabel("样值序号 $t$（以帧 m 的起点为 0，$N=16$）")
ax.set_ylabel("窗函数平方")
ax.grid(True, axis="y", color=S.LGRAY, lw=0.5)
ax.tick_params(labelsize=9.6, length=3, pad=2.5)
ax.legend(loc="upper left", frameon=False, fontsize=9.4, handlelength=2.0,
          labelspacing=0.28, ncol=1, bbox_to_anchor=(0.005, 1.0))

ax.text(1.5 * N - 0.5, 1.30, "重叠区：$N$ 个样值", ha="center", va="center",
        fontsize=9.2, color=S.INK)
S.save(fig, "pro", "ch02", "fig02-4.png")
