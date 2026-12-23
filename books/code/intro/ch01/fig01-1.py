# -*- coding: utf-8 -*-
"""图 1-1　连续信号 → 空间采样 → 4 bit 量化（示意）。

信号取 $s(t)=128+100\\sin(2\\pi t)$，幅度范围 0～255；采样 32 点；
量化到 4 bit（16 个电平，步长 16，重建电平 8, 24, ..., 248）。
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

S.setup()
plt.rcParams.update({"font.size": 9.6, "axes.labelsize": 9.6,
                     "xtick.labelsize": 8.6, "ytick.labelsize": 8.6})
fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.65))
fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.20, wspace=0.34)

t = np.linspace(0, 1, 4000)
s = 128 + 100 * np.sin(2 * np.pi * t)
n = 32
tk = (np.arange(n) + 0.5) / n
sk = 128 + 100 * np.sin(2 * np.pi * tk)
levels = np.arange(16) * 16 + 8

# (a) 连续信号
ax = axes[0]
ax.plot(t, s, color=S.DEEP, lw=1.5)
ax.set_xlim(0, 1)
ax.set_ylim(0, 260)
ax.set_yticks([0, 64, 128, 192, 255])
ax.set_xticks([0, 0.5, 1])
ax.set_xlabel("位置 / 时间")
ax.set_ylabel("亮度值（0～255）")
ax.set_title("(a) 连续信号", loc="left", fontsize=9.6, pad=4)

# (b) 采样
ax = axes[1]
ax.plot(t, s, color=S.LGRAY, lw=1.2)
ax.vlines(tk, 0, sk, color=S.DEEP_L, lw=0.7)
ax.plot(tk, sk, "o", ms=3.2, color=S.DEEP)
ax.set_xlim(0, 1)
ax.set_ylim(0, 260)
ax.set_yticks([0, 64, 128, 192, 255])
ax.set_xticks([0, 0.5, 1])
ax.set_xlabel("采样点序号 $k$")
ax.set_title("(b) 采样：32 个点", loc="left", fontsize=9.6, pad=4)

# (c) 4 bit 量化
ax = axes[2]
q = levels[np.clip(np.floor(s / 16).astype(int), 0, 15)]
ax.step(t, q, where="mid", color=S.GOLD, lw=1.3)
for lv in levels:
    ax.axhline(lv, color=S.GOLD_L, lw=0.4, zorder=0)
qk = levels[np.clip(np.floor(sk / 16).astype(int), 0, 15)]
ax.plot(tk, qk, "o", ms=3.0, color=S.RED, zorder=5)
ax.set_xlim(0, 1)
ax.set_ylim(0, 260)
ax.set_yticks([0, 64, 128, 192, 255])
ax.set_xticks([0, 0.5, 1])
ax.set_xlabel("位置 / 时间")
ax.set_title("(c) 量化到 4 bit", loc="left", fontsize=9.6, pad=4)
ax.text(0.97, 243, "16 级电平，步长 16", ha="right", va="center",
        fontsize=8.4, color=S.GOLD)

S.save(fig, "intro", "ch01", "fig01-1.png")
print("最大量化误差 =", round(float(np.abs(sk - qk).max()), 3))
