# -*- coding: utf-8 -*-
"""图 11-3　第 11 章例子的 8×8 量化后系数矩阵（numpy 计算）与重建块。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

N = 8
block = np.array([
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

F = C @ (block - 128) @ C.T
Fq = np.round(F / Q).astype(int)
rec = np.clip(np.round(C.T @ (Fq * Q) @ C + 128), 0, 255)

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.8), gridspec_kw={"width_ratios": [1, 1]})
fig.subplots_adjust(left=0.07, right=0.98, top=0.9, bottom=0.14, wspace=0.5)

ax = axes[0]
im = ax.imshow(Fq, cmap="Blues", vmin=0, vmax=5)
for k in range(N):
    for n in range(N):
        v = Fq[k, n]
        ax.text(n, k, str(v), ha="center", va="center", fontsize=10,
                color="white" if v >= 4 else (S.INK if v != 0 else S.GRAY),
                weight="bold" if v != 0 else "normal")
ax.set_xticks(range(N))
ax.set_yticks(range(N))
ax.set_xlabel("列 $n$")
ax.set_ylabel("行 $k$")
ax.grid(False)
cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, ticks=[0, 1, 2, 3, 4, 5])
cb.ax.tick_params(labelsize=9.5)
ax.set_title("量化后的系数 $F_q$（64 个里 4 个非零）", fontsize=10.5, pad=8, color=S.INK)

ax = axes[1]
err = rec - block
im2 = ax.imshow(err, cmap="RdBu_r", vmin=-4, vmax=4)
for k in range(N):
    for n in range(N):
        ax.text(n, k, "%d" % err[k, n], ha="center", va="center", fontsize=9.5,
                color=S.INK)
ax.set_xticks(range(N))
ax.set_yticks(range(N))
ax.set_xlabel("列 $n$")
ax.set_ylabel("行 $k$")
ax.grid(False)
cb2 = fig.colorbar(im2, ax=ax, fraction=0.046, pad=0.04, ticks=[-4, -2, 0, 2, 4])
cb2.ax.tick_params(labelsize=9.5)
ax.set_title("重建块减原块的误差", fontsize=10.5, pad=8, color=S.INK)

S.save(fig, "intro", "ch11", "fig11-3.png")
print("Fq nonzeros:", np.argwhere(Fq != 0).tolist(), "max err", int(np.abs(err).max()))
