# -*- coding: utf-8 -*-
"""图 7-3  4 点整数矩阵的行与浮点 DCT-II 基向量的对比（每个基向量一个子图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt


def dct2(N):
    A = np.zeros((N, N))
    for k in range(N):
        c = np.sqrt(1 / N) if k == 0 else np.sqrt(2 / N)
        for n in range(N):
            A[k, n] = c * np.cos(np.pi * (2 * n + 1) * k / (2 * N))
    return A


C = np.array([[1, 1, 1, 1], [2, 1, -1, -2], [1, -1, -1, 1], [1, -2, 2, -1]], dtype=float)
A = np.diag([0.5, 1 / np.sqrt(10), 0.5, 1 / np.sqrt(10)]) @ C
Adct = dct2(4)

S.setup()
fig, axes = plt.subplots(1, 4, figsize=(6.8, 2.35), sharey=True)
fig.subplots_adjust(left=0.085, right=0.985, top=0.90, bottom=0.20, wspace=0.14)

n = np.arange(4)
colors = [S.DEEP, S.GOLD, S.TEAL, S.RED]
for k, ax in enumerate(axes):
    ax.axhline(0, color=S.LGRAY, lw=0.7, zorder=0)
    ax.plot(n, Adct[k], color=colors[k], lw=1.4, zorder=3)
    ax.plot(n, A[k], "o", color=colors[k], ms=5.0, mfc="white", mew=1.3, zorder=5)
    ax.set_xticks(n)
    ax.set_xlim(-0.35, 3.35)
    ax.set_ylim(-0.80, 1.05)
    ax.set_title("$k=%d$" % k, fontsize=10.0, pad=4)
    ax.set_xlabel("$n$")
    d = np.abs(A[k] - Adct[k]).max()
    ax.text(1.5, 0.93, "偏差 %.4f" % d if d > 1e-9 else "与浮点相同",
            ha="center", va="center", fontsize=8.0, color=S.GRAY)

axes[0].set_ylabel("基向量取值")
S.save(fig, "pro", "ch07", "fig07-3.png")
