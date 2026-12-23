# -*- coding: utf-8 -*-
"""图 7-1  H.264 4×4 整数变换的一维蝶形流图（输入 4 点，输出 4 点）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.6, 3.3, xlim=(0, 100), ylim=(0, 56))

rows = [42, 30, 18, 6]          # 四行方框的下沿
h = 7.6
x1, w = 6, 30
x2 = 64

stage1 = ["$s_0 = x_0 + x_3$", "$s_1 = x_1 + x_2$", "$s_3 = x_0 - x_3$", "$s_2 = x_1 - x_2$"]
stage2 = ["$y_0 = s_0 + s_1$", "$y_2 = s_0 - s_1$", "$y_1 = s_2 + 2s_3$", "$y_3 = s_3 - 2s_2$"]

# 先画连线，压在方框下面
pairs = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 2), (2, 3), (3, 2), (3, 3)]
for a, b in pairs:
    y0 = rows[a] + h / 2
    y1 = rows[b] + h / 2
    S.arrow(ax, (x1 + w, y0), (x2, y1), color=S.DEEP_L, lw=0.9, mutation=8)

for i, y in enumerate(rows):
    S.box(ax, x1, y, w, h, stage1[i], fc=S.DEEP_BG, ec=S.DEEP, fs=8.6)
    S.box(ax, x2, y, w, h, stage2[i], fc=S.GOLD_L, ec=S.GOLD, fs=8.6)

S.label(ax, x1 + w / 2, 52.6, "第 1 级：加、减", fs=8.2, color=S.DEEP, weight="bold")
S.label(ax, x2 + w / 2, 52.6, "第 2 级：加减与 1 位左移", fs=8.2, color=S.GOLD, weight="bold")
S.label(ax, 50, 2.0, "乘以 2 用左移 1 位实现，整个 4 点变换没有乘法", fs=8.0, color=S.GRAY)

S.save(fig, "pro", "ch07", "fig07-1.png")
