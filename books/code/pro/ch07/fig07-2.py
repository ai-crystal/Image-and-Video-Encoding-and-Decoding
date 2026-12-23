# -*- coding: utf-8 -*-
"""图 7-2  HEVC 的 8 点整数 DCT-II 矩阵（7 比特定标，元素 64 表示 1）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

M = np.array([
    [64, 64, 64, 64, 64, 64, 64, 64],
    [89, 75, 50, 18, -18, -50, -75, -89],
    [83, 36, -36, -83, -83, -36, 36, 83],
    [75, -18, -89, -50, 50, 89, 18, -75],
    [64, -64, -64, 64, 64, -64, -64, 64],
    [50, -89, 18, 75, -75, -18, 89, -50],
    [36, -83, 83, -36, -36, 83, -83, 36],
    [18, -50, 75, -89, 89, -75, 50, -18],
], dtype=float)

S.setup()
fig, ax = plt.subplots(figsize=(5.7, 4.9))
fig.subplots_adjust(left=0.135, right=0.985, top=0.975, bottom=0.125)

im = ax.imshow(M, cmap="RdBu_r", vmin=-95, vmax=95)
ax.set_xticks(range(8))
ax.set_yticks(range(8))
ax.grid(False)
ax.set_xlabel("列索引 $n$")
ax.set_ylabel("行索引 $k$")

for i in range(8):
    for j in range(8):
        v = int(M[i, j])
        ax.text(j, i, str(v), ha="center", va="center", fontsize=8.6,
                color="white" if abs(v) > 50 else S.INK)

cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
cb.set_label("矩阵元素", fontsize=10.5)
cb.ax.tick_params(labelsize=9)
cb.outline.set_linewidth(0.6)

S.save(fig, "pro", "ch07", "fig07-2.png")
