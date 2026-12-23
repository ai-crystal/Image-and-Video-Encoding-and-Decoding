# -*- coding: utf-8 -*-
"""图 13-1　H.264 的宏块划分：16×16、16×8、8×16、8×8 以及 8×8 的进一步细分。"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

S.setup()
fig, axes = plt.subplots(2, 3, figsize=(6.6, 4.4))
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.02, wspace=0.12, hspace=0.22)


def frame(ax):
    ax.set_xlim(-1.5, 17.5)
    ax.set_ylim(17.5 + 3.2, -1.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 16, facecolor=S.BG, edgecolor=S.DEEP, lw=1.4))


def vline(ax, x, y0=0, y1=16, color=S.DEEP_L):
    ax.plot([x, x], [y0, y1], color=color, lw=1.0)


def hline(ax, y, x0=0, x1=16, color=S.DEEP_L):
    ax.plot([x0, x1], [y, y], color=color, lw=1.0)


ax = axes[0, 0]
frame(ax)
ax.text(8, 8, "16×16", ha="center", va="center", fontsize=11, color=S.INK)
ax.text(8, 20.4, "整个宏块一个矢量", ha="center", va="center", fontsize=9.2, color=S.GRAY)

ax = axes[0, 1]
frame(ax)
hline(ax, 8)
ax.text(8, 4, "16×8", ha="center", va="center", fontsize=10.5, color=S.INK)
ax.text(8, 12, "16×8", ha="center", va="center", fontsize=10.5, color=S.INK)
ax.text(8, 20.4, "上下两个分区", ha="center", va="center", fontsize=9.2, color=S.GRAY)

ax = axes[0, 2]
frame(ax)
vline(ax, 8)
ax.text(4, 8, "8×16", ha="center", va="center", fontsize=10.5, color=S.INK, rotation=90)
ax.text(12, 8, "8×16", ha="center", va="center", fontsize=10.5, color=S.INK, rotation=90)
ax.text(8, 20.4, "左右两个分区", ha="center", va="center", fontsize=9.2, color=S.GRAY)

ax = axes[1, 0]
frame(ax)
vline(ax, 8)
hline(ax, 8)
for cx, cy in [(4, 4), (12, 4), (4, 12), (12, 12)]:
    ax.text(cx, cy, "8×8", ha="center", va="center", fontsize=10.5, color=S.INK)
ax.text(8, 20.4, "四个 8×8 分区", ha="center", va="center", fontsize=9.2, color=S.GRAY)

ax = axes[1, 1]
frame(ax)
vline(ax, 8)
hline(ax, 8)
# 左上 8×8：两个 8×4
ax.add_patch(Rectangle((0, 0), 8, 8, facecolor=S.GOLD_L, edgecolor="none", alpha=0.55))
hline(ax, 4, 0, 8)
# 右上 8×8：两个 4×8
ax.add_patch(Rectangle((8, 0), 8, 8, facecolor=S.GREEN_L, edgecolor="none", alpha=0.6))
vline(ax, 12, 0, 8)
# 左下 8×8：四个 4×4
ax.add_patch(Rectangle((0, 8), 8, 8, facecolor=S.DEEP_XL, edgecolor="none", alpha=0.7))
vline(ax, 4, 8, 16)
hline(ax, 12, 0, 8)
ax.text(4, 2, "8×4", ha="center", va="center", fontsize=9.2, color=S.INK)
ax.text(4, 6, "8×4", ha="center", va="center", fontsize=9.2, color=S.INK)
ax.text(10, 4, "4×8", ha="center", va="center", fontsize=9.2, color=S.INK, rotation=90)
ax.text(14, 4, "4×8", ha="center", va="center", fontsize=9.2, color=S.INK, rotation=90)
for cx, cy in [(2, 10), (6, 10), (2, 14), (6, 14)]:
    ax.text(cx, cy, "4×4", ha="center", va="center", fontsize=8.0, color=S.INK)
ax.text(8, 20.4, "8×8 分区再细分", ha="center", va="center", fontsize=9.2, color=S.GRAY)

axes[1, 2].axis("off")
axes[1, 2].text(0.5, 0.72, "宏块 16×16\n4 个 8×8 亮度块\n1 个 Cb 块\n1 个 Cr 块",
                ha="center", va="center", fontsize=9.6, color=S.GRAY,
                transform=axes[1, 2].transAxes, linespacing=1.6)
axes[1, 2].text(0.5, 0.18, "分区越细，运动边界\n贴合得越好，\n但每个分区都要\n另付一个运动矢量",
                ha="center", va="center", fontsize=9.2, color=S.INK,
                transform=axes[1, 2].transAxes, linespacing=1.6)

S.save(fig, "intro", "ch13", "fig13-1.png")
