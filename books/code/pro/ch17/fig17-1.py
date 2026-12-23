# -*- coding: utf-8 -*-
"""图 17-1　AV1 的十种分区类型（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 2.80, ylim=(6.5, 49.0))

W = 11.5
xs = [3.0, 22.2, 41.4, 60.6, 79.8]
rows = [30.0, 12.0]
names = ["NONE", "HORZ", "VERT", "SPLIT", "HORZ_A",
         "HORZ_B", "VERT_A", "VERT_B", "HORZ_4", "VERT_4"]


def base(x, y):
    S.rect(ax, x, y, W, W, fc=S.DEEP_BG, ec=S.DEEP, lw=1.1, zorder=3)


def ln(p0, p1, c=S.DEEP):
    S.line(ax, p0, p1, color=c, lw=1.1, zorder=4)


for i, name in enumerate(names):
    x = xs[i % 5]
    y = rows[i // 5]
    base(x, y)
    if name == "HORZ":
        ln((x, y + W / 2), (x + W, y + W / 2))
    elif name == "VERT":
        ln((x + W / 2, y), (x + W / 2, y + W))
    elif name == "SPLIT":
        ln((x, y + W / 2), (x + W, y + W / 2))
        ln((x + W / 2, y), (x + W / 2, y + W))
    elif name == "HORZ_A":
        ln((x, y + W / 2), (x + W, y + W / 2))
        ln((x + W / 2, y + W / 2), (x + W / 2, y + W))
    elif name == "HORZ_B":
        ln((x, y + W / 2), (x + W, y + W / 2))
        ln((x + W / 2, y), (x + W / 2, y + W / 2))
    elif name == "VERT_A":
        ln((x + W / 2, y), (x + W / 2, y + W))
        ln((x, y + W / 2), (x + W / 2, y + W / 2))
    elif name == "VERT_B":
        ln((x + W / 2, y), (x + W / 2, y + W))
        ln((x + W / 2, y + W / 2), (x + W, y + W / 2))
    elif name == "HORZ_4":
        for k in (1, 2, 3):
            ln((x, y + k * W / 4), (x + W, y + k * W / 4))
    elif name == "VERT_4":
        for k in (1, 2, 3):
            ln((x + k * W / 4, y), (x + k * W / 4, y + W))
    S.label(ax, x + W / 2, y - 2.6, name, fs=8.4, color=S.INK)

S.label(ax, 3.0, 46.5, "一个方块被递归划分时可选的分区方式", fs=8.8, color=S.INK, ha="left")

S.save(fig, "pro", "ch17", "fig17-1.png")
