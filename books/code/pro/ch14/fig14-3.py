# -*- coding: utf-8 -*-
"""图 14-2  一个 ANS 玩具例子的解码表与状态转移（M=8，f=(4,2,2)）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import figstyle as S

M = 8
F = {"A": 4, "B": 2, "C": 2}
C = {"A": 0, "B": 4, "C": 6}
syms = ["A", "B", "C"]
color = {"A": S.DEEP_BG, "B": S.GOLD_L, "C": S.GREEN_L}

table = []
for s in syms:
    table += [s] * F[s]

states = list(range(8, 16))
grid = np.zeros((len(states), 3), dtype=int)
for i, x in enumerate(states):
    for j, s in enumerate(syms):
        grid[i, j] = (x // F[s]) * M + (x % F[s]) + C[s]
print("slot->sym", table)
print(grid)

S.setup()
fig = plt.figure(figsize=(6.6, 2.9))
ax1 = fig.add_axes([0.04, 0.68, 0.92, 0.22])
ax2 = fig.add_axes([0.20, 0.04, 0.74, 0.48])

# (a) 解码表
ax1.set_xlim(-0.1, M + 0.1)
ax1.set_ylim(-0.7, 1.05)
ax1.axis("off")
for k, s in enumerate(table):
    ax1.add_patch(Rectangle((k, 0), 1, 1, facecolor=color[s], edgecolor=S.GRAY, lw=0.7))
    ax1.text(k + 0.5, 0.5, s, ha="center", va="center", fontsize=9.5, color=S.INK)
    ax1.text(k + 0.5, -0.28, "槽 %d" % k, ha="center", va="center", fontsize=8.0, color=S.GRAY)
fig.text(0.03, 0.955, "(a) 解码表：$x$ 除以 8 的余数落在哪个槽，就解出哪个符号",
         ha="left", va="top", fontsize=8.6, color=S.INK)

# (b) 状态转移
ax2.set_xlim(-1.05, 3.05)
ax2.set_ylim(-0.15, len(states) + 0.35)
ax2.axis("off")
for j, s in enumerate(syms):
    ax2.text(j + 0.5, len(states) - 0.05, "符号 " + s, ha="center", va="bottom",
             fontsize=8.6, color=S.INK)
for i, x in enumerate(states):
    y = len(states) - 1 - i
    ax2.text(-0.12, y + 0.46, "$x=%d$" % x, ha="right", va="center", fontsize=8.2, color=S.GRAY)
    for j in range(3):
        ax2.add_patch(Rectangle((j, y), 1, 0.92, facecolor="white", edgecolor=S.LGRAY, lw=0.6))
        ax2.text(j + 0.5, y + 0.46, str(grid[i, j]), ha="center", va="center",
                 fontsize=8.4, color=S.DEEP)
fig.text(0.03, 0.585, "(b) 编码：由状态 $x$ 与待编符号算出下一状态",
         ha="left", va="top", fontsize=8.6, color=S.INK)

S.save(fig, "pro", "ch14", "fig14-3.png")
