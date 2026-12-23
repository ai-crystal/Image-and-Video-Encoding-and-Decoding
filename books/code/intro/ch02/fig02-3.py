# -*- coding: utf-8 -*-
"""图 2-3　压缩比的量级示意（非实测数据）。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

ROWS = [
    ("无损图像\nPNG、ZIP", 2.0, 3.0, S.TEAL, "约 2～3 倍"),
    ("有损图像\nJPEG", 10.0, 40.0, S.GOLD, "十几倍到几十倍"),
    ("有损视频\nH.264 等", 100.0, 300.0, S.DEEP, "上百倍"),
]

fig, ax = S.canvas(6.6, 2.6)
for k, (name, lo, hi, col, txt) in enumerate(ROWS):
    y = 2 - k
    ax.barh(y, hi - lo, left=lo, height=0.42, color=col, alpha=0.85,
            edgecolor="none")
    ax.text(hi * 1.15, y, txt, va="center", ha="left", fontsize=8.8,
            color=S.INK)
ax.axvline(1.0, color=S.GRAY, lw=0.9, ls="--")
ax.text(1.08, 2.52, "原始数据", fontsize=8.6, color=S.GRAY, ha="left",
        va="bottom")
ax.set_yticks([2, 1, 0])
ax.set_yticklabels([r[0] for r in ROWS], fontsize=9.0)
ax.set_xscale("log")
ax.set_xlim(0.8, 1500)
ax.set_ylim(-0.55, 2.75)
ax.set_xticks([1, 3, 10, 30, 100, 300, 1000])
ax.set_xticklabels(["1", "3", "10", "30", "100", "300", "1000"])
ax.set_xlabel("压缩比（原始码率 ÷ 压缩后码率，对数刻度）")
ax.grid(axis="y", visible=False)
fig.subplots_adjust(left=0.185, right=0.98, top=0.96, bottom=0.20)
S.save(fig, "intro", "ch02", "fig02-3.png")
