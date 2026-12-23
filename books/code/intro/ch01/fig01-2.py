# -*- coding: utf-8 -*-
"""图 1-2　几种常见格式的未压缩码率（按 宽×高×每像素样本数×帧率×位深 计算）。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# (名称, 宽, 高, 每像素样本数, 帧率, 位深)
CFG = [
    ("720p30  4:2:0  8 bit", 1280, 720, 1.5, 30, 8),
    ("1080p30  4:2:0  8 bit", 1920, 1080, 1.5, 30, 8),
    ("1080p30  RGB  8 bit", 1920, 1080, 3.0, 30, 8),
    ("1080p60  4:2:0  8 bit", 1920, 1080, 1.5, 60, 8),
    ("2160p30  4:2:0  8 bit", 3840, 2160, 1.5, 30, 8),
    ("2160p60  4:2:0 10 bit", 3840, 2160, 1.5, 60, 10),
]
names = [c[0] for c in CFG]
rate = np.array([c[1] * c[2] * c[3] * c[4] * c[5] / 1e6 for c in CFG])  # Mbit/s

fig, ax = S.canvas(6.6, 3.1)
y = np.arange(len(CFG))
colors = [S.DEEP_L] * 4 + [S.DEEP, S.DEEP]
bars = ax.barh(y, rate, height=0.58, color=colors, edgecolor="none")
ax.set_yticks(y)
ax.set_yticklabels(names, fontsize=9.0)
ax.set_xscale("log")
ax.set_xlim(100, 30000)
ax.set_xticks([100, 300, 1000, 3000, 10000])
ax.set_xticklabels(["100", "300", "1 000", "3 000", "10 000"])
ax.set_xlabel("未压缩码率（Mbit/s，对数刻度）")
ax.grid(axis="y", visible=False)
for b, r in zip(bars, rate):
    txt = "%.0f Mbit/s" % r if r >= 100 else "%.1f Mbit/s" % r
    if r >= 1000:
        txt = "%.2f Gbit/s" % (r / 1000)
    ax.text(b.get_width() * 1.12, b.get_y() + b.get_height() / 2, txt,
            va="center", ha="left", fontsize=8.8, color=S.INK)
fig.subplots_adjust(left=0.255, right=0.975, top=0.97, bottom=0.17)
S.save(fig, "intro", "ch01", "fig01-2.png")
for n, r in zip(names, rate):
    print(n, round(r, 2))
