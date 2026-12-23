# -*- coding: utf-8 -*-
"""图 11-2　8×8 块的 zigzag 扫描顺序，高亮第 11 章例子里的 4 个非零系数。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

N = 8
order = np.zeros((N, N), dtype=int)
seq = []
for s in range(2 * N - 1):
    pts = [(k, s - k) for k in range(N) if 0 <= s - k < N]
    if s % 2 == 0:                      # 偶数条对角线：从行号大的一端往上走
        pts = pts[::-1]
    for p in pts:
        order[p] = len(seq)
        seq.append(p)

S.setup()
fig, ax = plt.subplots(figsize=(5.2, 5.4))
fig.subplots_adjust(left=0.08, right=0.98, top=0.94, bottom=0.07)

seed = np.array([
    [114, 118, 127, 134, 137, 136, 133, 135],
    [115, 119, 127, 134, 137, 136, 134, 136],
    [116, 120, 128, 135, 138, 137, 135, 137],
    [117, 121, 128, 135, 138, 137, 136, 138],
    [118, 122, 129, 136, 139, 138, 137, 139],
    [119, 123, 130, 136, 139, 139, 138, 140],
    [120, 124, 131, 137, 140, 140, 139, 141],
    [121, 125, 131, 138, 141, 140, 140, 142]])
Q = np.array([
    [16, 11, 10, 16, 24, 40, 51, 61],
    [12, 12, 14, 19, 26, 58, 60, 55],
    [14, 13, 16, 24, 40, 57, 69, 56],
    [14, 17, 22, 29, 51, 87, 80, 62],
    [18, 22, 37, 56, 68, 109, 103, 77],
    [24, 35, 55, 64, 81, 104, 113, 92],
    [49, 64, 78, 87, 103, 121, 120, 101],
    [72, 92, 95, 98, 112, 100, 103, 99]])
C = np.zeros((N, N))
for k in range(N):
    for n in range(N):
        c = np.sqrt(1.0 / N) if k == 0 else np.sqrt(2.0 / N)
        C[k, n] = c * np.cos(np.pi * (2 * n + 1) * k / (2 * N))
Fq = np.round((C @ (seed - 128) @ C.T) / Q).astype(int)
hot = {(k, n) for k in range(N) for n in range(N) if Fq[k, n] != 0}

for k in range(N):                      # k 为行号
    for n in range(N):                  # n 为列号
        diag = k + n
        fc = S.DEEP_BG if diag % 2 == 0 else "white"
        if (k, n) in hot:
            fc = S.GOLD_L
        ax.add_patch(Rectangle((n - 0.5, k - 0.5), 1, 1, facecolor=fc,
                               edgecolor=S.LGRAY, linewidth=0.6))
        col = S.INK if (k, n) not in hot else S.RED
        ax.text(n, k, str(order[k, n]), ha="center", va="center", fontsize=10.5,
                color=col, weight="bold" if (k, n) in hot else "normal")

ax.set_xlim(-0.65, N - 0.35)
ax.set_ylim(N - 0.35, -0.65)
ax.set_aspect("equal")
ax.axis("off")
for n in range(N):
    ax.text(n, -0.92, str(n), ha="center", va="center", fontsize=9.5, color=S.GRAY)
for k in range(N):
    ax.text(-0.92, k, str(k), ha="center", va="center", fontsize=9.5, color=S.GRAY)
ax.text(N / 2 - 0.5, -1.55, "列序号", ha="center", va="center", fontsize=10, color=S.GRAY)
ax.text(-1.55, N / 2 - 0.5, "行序号", ha="center", va="center", fontsize=10,
        color=S.GRAY, rotation=90)
S.save(fig, "intro", "ch11", "fig11-2.png")
