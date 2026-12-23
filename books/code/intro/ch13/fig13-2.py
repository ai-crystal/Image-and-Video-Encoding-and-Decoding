# -*- coding: utf-8 -*-
"""图 13-2　HEVC 的 CTU 四叉树划分（左）与一个 CU 内部的 PU、TU 划分（右）。"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.5), gridspec_kw={"width_ratios": [1.0, 1.0]})
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.04, wspace=0.16)

FILL = {32: S.DEEP_BG, 16: S.GOLD_L, 8: S.GREEN_L}

# 左图：CTU 64×64 的四叉树叶子
leaves = []


def q(x, y, s):
    h = s // 2
    return [(x, y, h), (x + h, y, h), (x, y + h, h), (x + h, y + h, h)]


leaves += q(0, 0, 16)         # 左上 16×16 再分成四个 8×8
leaves += [(16, 0, 16), (0, 16, 16), (16, 16, 16)]   # 左上 32 内其余三个 16×16
leaves += [(32, 0, 32)]                                # 右上 32 不再分
leaves += q(0, 32, 32)                                 # 左下 32 分成四个 16×16
leaves += [(32, 32, 32)]                               # 右下 32 不再分

ax = axes[0]
for (x, y, s) in leaves:
    ax.add_patch(Rectangle((x, y), s, s, facecolor=FILL[s], edgecolor=S.DEEP,
                           lw=1.0, alpha=0.95))
ax.add_patch(Rectangle((0, 0), 64, 64, facecolor="none", edgecolor=S.INK, lw=1.6))
ax.set_xlim(-3, 67)
ax.set_ylim(71, -3)
ax.set_aspect("equal")
ax.axis("off")
for (x, y, s) in leaves:
    if s in (16, 32):
        ax.text(x + s / 2, y + s / 2, "%d×%d" % (s, s), ha="center", va="center",
                fontsize=9.4 if s == 16 else 10.4, color=S.INK)
ax.text(32, 69.0, "从 64×64 的 CTU 起分，最深的块为 8×8", ha="center", va="center",
        fontsize=9.2, color=S.GRAY)

# 右图：一个 32×32 CU 的 PU 与 TU
ax = axes[1]
ax.add_patch(Rectangle((0, 0), 32, 32, facecolor=S.BG, edgecolor=S.DEEP, lw=1.4))
# PU：2N×nU，上 32×8，下 32×24
ax.plot([0, 32], [8, 8], color=S.INK, lw=1.6)
# TU：四个 16×16
ax.plot([16, 16], [0, 32], color=S.GOLD, lw=1.4, ls=(0, (4, 3)))
ax.plot([0, 32], [16, 16], color=S.GOLD, lw=1.4, ls=(0, (4, 3)))
ax.set_xlim(-3, 35)
ax.set_ylim(40, -3)
ax.set_aspect("equal")
ax.axis("off")
ax.text(7.5, 4, "PU 32×8", ha="center", va="center", fontsize=8.6, color=S.INK)
ax.text(7.5, 28.5, "PU 32×24", ha="center", va="center", fontsize=8.6, color=S.INK)
ax.text(8, 12, "TU\n16×16", ha="center", va="center", fontsize=8.6, color=S.GOLD,
        linespacing=1.4)
ax.text(24, 12, "TU\n16×16", ha="center", va="center", fontsize=8.6, color=S.GOLD,
        linespacing=1.4)
ax.text(8, 20.5, "TU\n16×16", ha="center", va="center", fontsize=8.6, color=S.GOLD,
        linespacing=1.4)
ax.text(24, 20.5, "TU\n16×16", ha="center", va="center", fontsize=8.6, color=S.GOLD,
        linespacing=1.4)
ax.text(16, 35.6, "一个 32×32 的 CU 内部：", ha="center", va="center",
        fontsize=9.0, color=S.GRAY)
ax.text(16, 38.4, "实线为 PU 边界，虚线为 TU 边界", ha="center", va="center",
        fontsize=9.0, color=S.GRAY)

S.save(fig, "intro", "ch13", "fig13-2.png")
