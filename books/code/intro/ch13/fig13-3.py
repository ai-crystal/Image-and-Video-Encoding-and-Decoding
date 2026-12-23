# -*- coding: utf-8 -*-
"""图 13-3　H.264 的 9 种帧内方向与 HEVC 的 35 种帧内模式对比（方向位置为示意）。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def draw_block(ax, alphas, color, label, dot_label, length=0.34, lw=1.0, ms=8):
    ax.add_patch(Rectangle((0, 0), 1, 1, facecolor=S.BG, edgecolor=S.DEEP, lw=1.2,
                           zorder=1))
    # 参考样本：上方一行与左方一列，并向外延伸一段
    ax.plot([-0.12, 1.32], [0, 0], color=S.GRAY, lw=2.6, solid_capstyle="butt",
            zorder=2)
    ax.plot([0, 0], [1.32, -0.12], color=S.GRAY, lw=2.6, solid_capstyle="butt",
            zorder=2)
    C = np.array([0.5, 0.5])
    for a in alphas:
        rad = np.deg2rad(a)
        v = np.array([np.sin(rad), np.cos(rad)])      # 屏幕坐标：x 右 y 下
        cand = []
        if v[1] > 1e-9:
            cand.append(0.5 / v[1])
        if v[0] < -1e-9:
            cand.append(0.5 / (-v[0]))
        if v[0] > 1e-9:
            cand.append(0.5 / v[0])
        if v[1] < -1e-9:
            cand.append(0.5 / (-v[1]))
        t = min(cand)
        start = C - t * v
        end = start + v * length
        ax.annotate("", xy=end, xytext=start,
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                    shrinkA=0, shrinkB=0, mutation_scale=ms), zorder=4)
    ax.text(0.5, 0.82, dot_label, ha="center", va="center", fontsize=8.8, color=S.GOLD)
    ax.text(0.45, -0.30, "上方参考样本", ha="center", va="center", fontsize=8.6,
            color=S.GRAY)
    ax.text(-0.42, 0.45, "左方参考样本", ha="center", va="center", fontsize=8.6,
            color=S.GRAY, rotation=90)
    ax.text(0.45, 1.46, label, ha="center", va="center", fontsize=9.4, color=S.INK)


S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.4))
fig.subplots_adjust(left=0.03, right=0.98, top=0.99, bottom=0.03, wspace=0.05)

h264 = [-45, -22.5, 0, 22.5, 45, 67.5, 90, 112.5]
draw_block(axes[0], h264, S.DEEP, "H.264 的 4×4 亮度块：8 个方向 + DC（共 9 种）", "DC")

hevc = np.linspace(-45, 112.5, 33)
draw_block(axes[1], hevc, S.TEAL,
           "HEVC：33 个角度 + Planar、DC（共 35 种）", "Planar\nDC")

for ax in axes:
    ax.set_xlim(-0.62, 1.42)
    ax.set_ylim(1.60, -0.48)
    ax.set_aspect("equal")
    ax.axis("off")

S.save(fig, "intro", "ch13", "fig13-3.png")
