# -*- coding: utf-8 -*-
"""图 14-1　VVC 的 QTMT 划分：一个 128×128 的 CTU 的四叉树与多类型树，右为几种划分形式。"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.7, 3.6), gridspec_kw={"width_ratios": [1.45, 1.0]})
fig.subplots_adjust(left=0.02, right=0.99, top=0.98, bottom=0.12, wspace=0.08)

ax = axes[0]
C_QT, C_TT, C_BT, C_QT2 = S.DEEP_BG, S.GOLD_L, S.GREEN_L, S.DEEP_XL


def cell(x, y, w, h, fc, text=None, fs=8.4, rot=0):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=S.DEEP, lw=0.9))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
                color=S.INK, rotation=rot, linespacing=1.3)


cell(0, 0, 64, 64, C_QT, "四叉树叶\n64×64")
# 右上：水平三叉树 1:2:1
cell(64, 0, 64, 16, C_TT)
cell(64, 16, 64, 32, C_TT, "水平三叉树 1:2:1", fs=8.3)
cell(64, 48, 64, 16, C_TT)
# 左下：垂直二叉树 1:1
cell(0, 64, 32, 64, C_BT, "垂直二叉树\n1:1", fs=8.3, rot=90)
cell(32, 64, 32, 64, C_BT)
# 右下：先四叉树，再对其中一个 32×32 做水平二叉树
cell(64, 64, 32, 32, C_QT2)
cell(96, 64, 32, 32, C_QT2, "再四叉", fs=8.3)
cell(64, 96, 32, 32, C_QT2)
cell(96, 96, 32, 32, C_QT2)
ax.add_patch(Rectangle((64, 64), 32, 16, facecolor=C_BT, edgecolor=S.DEEP, lw=0.9))
ax.plot([64, 96], [80, 80], color=S.DEEP, lw=0.9)
ax.text(80, 72, "再二叉", ha="center", va="center", fontsize=7.9, color=S.INK)
ax.add_patch(Rectangle((0, 0), 128, 128, facecolor="none", edgecolor=S.INK, lw=1.6))
ax.set_xlim(-4, 132)
ax.set_ylim(130, -4)
ax.set_aspect("equal")
ax.axis("off")

# 右图：几种划分形式
ax = axes[1]
forms = [
    (0, 0, "四叉树 1:1:1:1", "qt"),
    (1, 0, "水平二叉树 1:1", "bh"),
    (0, 1, "垂直二叉树 1:1", "bv"),
    (1, 1, "水平三叉树 1:2:1", "th"),
]
side = 34.0
gap = 10.0
for (cx, cy, name, kind) in forms:
    x0 = 2 + cx * (side + gap)
    y0 = 2 + cy * (side + gap + 4.0)
    ax.add_patch(Rectangle((x0, y0), side, side, facecolor=S.BG, edgecolor=S.DEEP,
                           lw=0.9))
    if kind == "qt":
        ax.plot([x0 + side / 2, x0 + side / 2], [y0, y0 + side], color=S.DEEP, lw=0.9)
        ax.plot([x0, x0 + side], [y0 + side / 2, y0 + side / 2], color=S.DEEP, lw=0.9)
    elif kind == "bh":
        ax.plot([x0, x0 + side], [y0 + side / 2, y0 + side / 2], color=S.DEEP, lw=0.9)
    elif kind == "bv":
        ax.plot([x0 + side / 2, x0 + side / 2], [y0, y0 + side], color=S.DEEP, lw=0.9)
    elif kind == "th":
        ax.plot([x0, x0 + side], [y0 + side / 4, y0 + side / 4], color=S.DEEP, lw=0.9)
        ax.plot([x0, x0 + side], [y0 + 3 * side / 4, y0 + 3 * side / 4], color=S.DEEP,
                lw=0.9)
    ax.text(x0 + side / 2, y0 - 3.2, name, ha="center", va="center", fontsize=8.2,
            color=S.INK)
ax.set_xlim(0, 82)
ax.set_ylim(0, 82)
ax.set_aspect("equal")
ax.axis("off")

legend = "色块：深蓝＝四叉树，金＝三叉树，绿＝二叉树，浅蓝＝嵌套四叉树"
fig.text(0.02, 0.015, legend, fontsize=8.2, color=S.GRAY)
S.save(fig, "intro", "ch14", "fig14-1.png")
