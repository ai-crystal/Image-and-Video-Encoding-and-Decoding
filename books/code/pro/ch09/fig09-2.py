# -*- coding: utf-8 -*-
"""图 9-2  SAO 边缘偏移的四种方向：当前样本 c 与两个邻点 a、b 的比较。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.6, 2.5, xlim=(0, 100), ylim=(0, 50))

cs = 5.4                      # 小格边长
cy = 30                       # 小格中心高度
centers = [15, 38, 62, 85]
names = ["水平", "垂直", "135° 对角", "45° 对角"]
# 两个邻点相对中心的偏移（行、列），行向下为正
offsets = [((0, -1), (0, 1)), ((-1, 0), (1, 0)), ((-1, -1), (1, 1)), ((-1, 1), (1, -1))]

for k, cx in enumerate(centers):
    for r in (-1, 0, 1):
        for c in (-1, 0, 1):
            x = cx + c * cs - cs / 2
            y = cy - r * cs - cs / 2
            S.rect(ax, x, y, cs, cs, fc=S.BG, ec=S.LGRAY, lw=0.7, zorder=1)
    (r1, c1), (r2, c2) = offsets[k]
    for (r, c), tag in (((r1, c1), "a"), ((r2, c2), "b")):
        x = cx + c * cs - cs / 2
        y = cy - r * cs - cs / 2
        S.rect(ax, x, y, cs, cs, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.8, zorder=3)
        S.label(ax, cx + c * cs, cy - r * cs, tag, fs=8.6, color=S.DEEP, zorder=5)
    S.rect(ax, cx - cs / 2, cy - cs / 2, cs, cs, fc=S.GOLD_L, ec=S.GOLD, lw=1.0, zorder=4)
    S.label(ax, cx, cy, "c", fs=8.8, color=S.GOLD, weight="bold", zorder=5)
    S.label(ax, cx, 12.5, names[k], fs=8.6, color=S.INK)

S.label(ax, 50, 4.0, "c 为当前样本，a、b 为方向上的两个邻点；比较 c 与 a、b 的大小关系决定偏移类别",
        fs=8.0, color=S.GRAY)

S.save(fig, "pro", "ch09", "fig09-2.png")
