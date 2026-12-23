# -*- coding: utf-8 -*-
"""图 10-1  DCT-II、DST-VII、DCT-VIII 的前三个交流基函数（N=8，按公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

N = 8
n = np.arange(N)


def dct2(k, N=8):
    c = np.sqrt(1 / N) if k == 0 else np.sqrt(2 / N)
    return c * np.cos(np.pi * (2 * n[:N] + 1) * k / (2 * N))


def dct8(k, N=8):
    return np.sqrt(2 / N) * np.cos(np.pi * (2 * n[:N] + 1) * (2 * k + 1) / (4 * N))


def dst7(k, N=8):
    return np.sqrt(4 / (2 * N + 1)) * np.sin(np.pi * (2 * k + 1) * (n[:N] + 1) / (2 * N + 1))


S.setup()
fig, axes = plt.subplots(3, 3, figsize=(6.6, 5.0), sharex=True, sharey=True)
fig.subplots_adjust(left=0.105, right=0.985, top=0.93, bottom=0.09, hspace=0.34, wspace=0.12)

rows = [("DCT-II", dct2, S.DEEP), ("DST-VII", dst7, S.GOLD), ("DCT-VIII", dct8, S.TEAL)]
ks = [1, 2, 3]

for i, (name, fn, col) in enumerate(rows):
    for j, k in enumerate(ks):
        ax = axes[i, j]
        ax.axhline(0, color=S.LGRAY, lw=0.7, zorder=0)
        ax.plot(n, fn(k), "-o", color=col, lw=1.3, ms=4.2, mfc="white", mew=1.1)
        ax.set_xlim(-0.4, 7.4)
        ax.set_ylim(-0.62, 0.62)
        ax.set_xticks([0, 2, 4, 6])
        if i == 0:
            ax.set_title("$k=%d$" % k, fontsize=9.6, pad=3)
        if j == 0:
            ax.set_ylabel(name, fontsize=9.6)
        if i == 2:
            ax.set_xlabel("$n$")

S.save(fig, "pro", "ch10", "fig10-1.png")
