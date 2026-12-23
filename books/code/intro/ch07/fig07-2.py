# -*- coding: utf-8 -*-
"""图 7-2　JPEG 标准的亮度与色度量化表（ISO/IEC 10918-1 表 K.1、K.2）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LogNorm  # noqa: E402

YT = np.array([
    [16, 11, 10, 16, 24, 40, 51, 61],
    [12, 12, 14, 19, 26, 58, 60, 55],
    [14, 13, 16, 24, 40, 57, 69, 56],
    [14, 17, 22, 29, 51, 87, 80, 62],
    [18, 22, 37, 56, 68, 109, 103, 77],
    [24, 35, 55, 64, 81, 104, 113, 92],
    [49, 64, 78, 87, 103, 121, 120, 101],
    [72, 92, 95, 98, 112, 100, 103, 99]])
CT = np.array([
    [17, 18, 24, 47, 99, 99, 99, 99],
    [18, 21, 26, 66, 99, 99, 99, 99],
    [24, 26, 56, 99, 99, 99, 99, 99],
    [47, 66, 99, 99, 99, 99, 99, 99],
    [99, 99, 99, 99, 99, 99, 99, 99],
    [99, 99, 99, 99, 99, 99, 99, 99],
    [99, 99, 99, 99, 99, 99, 99, 99],
    [99, 99, 99, 99, 99, 99, 99, 99]])

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.4))
fig.subplots_adjust(left=0.02, right=0.98, top=0.97, bottom=0.16, wspace=0.22)
norm = LogNorm(vmin=1, vmax=128)
for ax, tab, name in zip(axes, (YT, CT), ("（a）亮度量化表", "（b）色度量化表")):
    im = ax.imshow(tab, cmap="YlOrBr", norm=norm, interpolation="nearest")
    for i in range(8):
        for j in range(8):
            ax.text(j, i, "%d" % tab[i, j], ha="center", va="center", fontsize=8.0,
                    color="white" if tab[i, j] >= 60 else S.INK)
    ax.set_xticks(range(8))
    ax.set_yticks(range(8))
    ax.tick_params(length=0)
    ax.grid(False)
    ax.set_xlabel(name)
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    cb.set_ticks([1, 2, 4, 8, 16, 32, 64, 128])
    cb.set_ticklabels(["1", "2", "4", "8", "16", "32", "64", "128"])
    cb.ax.tick_params(labelsize=8.6)

S.save(fig, "intro", "ch07", "fig07-2.png")
