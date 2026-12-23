# -*- coding: utf-8 -*-
"""图 8-1  二级二维小波分解的子带结构（LL1 再被分成四块）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(5.3, 5.3, xlim=(0, 100), ylim=(0, 100))

x0, x1 = 12, 88
y0, y1 = 12, 88
mid = 50

# 一级分解的四个子带
S.rect(ax, x0, mid, 38, 38, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.9)
S.rect(ax, mid, mid, 38, 38, fc=S.GOLD_L, ec=S.GOLD, lw=0.9)
S.rect(ax, x0, y0, 38, 38, fc=S.GOLD_L, ec=S.GOLD, lw=0.9)
S.rect(ax, mid, y0, 38, 38, fc=S.BG, ec=S.GRAY, lw=0.9)

# 二级分解：把 LL1 再分成四块
s = 19
S.rect(ax, x0, y1 - s, s, s, fc=S.DEEP_BG, ec=S.DEEP, lw=1.0)
S.rect(ax, x0 + s, y1 - s, s, s, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.8)
S.rect(ax, x0, y1 - 2 * s, s, s, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.8)
S.rect(ax, x0 + s, y1 - 2 * s, s, s, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.8)

S.label(ax, x0 + s / 2, y1 - s / 2, "LL2", fs=8.6, color=S.DEEP, weight="bold")
S.label(ax, x0 + 1.5 * s, y1 - s / 2, "HL2", fs=8.2, color=S.DEEP)
S.label(ax, x0 + s / 2, y1 - 1.5 * s, "LH2", fs=8.2, color=S.DEEP)
S.label(ax, x0 + 1.5 * s, y1 - 1.5 * s, "HH2", fs=8.2, color=S.DEEP)

S.label(ax, 69, 69, "HL1\n水平高频", fs=8.6, color=S.GOLD, weight="bold")
S.label(ax, 31, 31, "LH1\n垂直高频", fs=8.6, color=S.GOLD, weight="bold")
S.label(ax, 69, 31, "HH1\n对角高频", fs=8.6, color=S.GRAY)

S.label(ax, 50, 96, "第二级把 LL1 再分成四块，LL2 保留最粗的近似", fs=8.2, color=S.INK)
S.label(ax, 50, 5, "水平方向：低频在左，高频在右", fs=8.2, color=S.GRAY)
S.label(ax, 4.5, 50, "垂直方向：低频在上，高频在下", fs=8.2, color=S.GRAY, rotation=90)

S.save(fig, "pro", "ch08", "fig08-1.png")
