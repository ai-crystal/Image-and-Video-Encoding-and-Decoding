# -*- coding: utf-8 -*-
"""图 13-1  CABAC 的编码流程：二值化、上下文选择、区间更新、重归一化与状态反馈。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.0)

y1, h = 30, 14
xs = [2, 22.5, 43, 63.5, 84]
w = 15.5
texts = ["语法元素\n系数、MV 差", "二值化\n一元、EGk 码", "选择上下文\n按 ctxIdx 查表", "区间更新\nrange 与 low", "重归一化\n移出比特"]
cols = [S.DEEP_BG, S.BG, S.GOLD_L, S.BG, S.GREEN_L]
ecs = [S.DEEP_L, S.DEEP_L, S.GOLD, S.DEEP_L, S.GREEN]
for x, t, fc, ec in zip(xs, texts, cols, ecs):
    S.box(ax, x, y1, w, h, t, fc=fc, ec=ec, fs=8.2)
for i in range(4):
    S.arrow(ax, (xs[i] + w + 0.3, y1 + h / 2), (xs[i + 1] - 0.3, y1 + h / 2))

# 状态反馈
S.box(ax, 40, 10, 26, 13, "状态转移表\nMPS 升，LPS 降", fc=S.BG, ec=S.DEEP_L, fs=8.2)
S.arrow(ax, (57.5, y1 - 0.3), (57.5, 23.3), color=S.DEEP)
S.arrow(ax, (47.0, 23.3), (47.0, y1 - 0.3), color=S.DEEP)
S.label(ax, 59.0, 26.5, "常规 bin", fs=8.0, color=S.GRAY, ha="left")
S.label(ax, 44.5, 26.5, "更新后", fs=8.0, color=S.GRAY, ha="right")

S.label(ax, 50, 4.5, "旁路 bin 不进状态机：区间对半分，按 bin 取上半或下半，照样重归一化",
        fs=8.0, color=S.GRAY)

S.save(fig, "pro", "ch13", "fig13-3.png")
