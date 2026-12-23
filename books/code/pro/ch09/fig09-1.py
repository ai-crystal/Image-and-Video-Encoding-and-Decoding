# -*- coding: utf-8 -*-
"""图 9-1  去块滤波的边界样本与滤波区间（p3 p2 p1 p0 | q0 q1 q2 q3）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.6, 2.5, xlim=(0, 100), ylim=(0, 50))

names = ["p3", "p2", "p1", "p0", "q0", "q1", "q2", "q3"]
x0, cw = 10, 10
yb, ch = 24, 14

for i, nm in enumerate(names):
    x = x0 + i * cw
    changed = nm in ("p2", "p1", "p0", "q0", "q1", "q2")
    S.rect(ax, x, yb, cw, ch, fc=S.GOLD_L if changed else S.BG, ec=S.GRAY, lw=0.8)
    S.label(ax, x + cw / 2, yb + ch / 2, nm, fs=9.0, color=S.INK)

# 块边界
S.line(ax, (x0 + 4 * cw, yb - 4), (x0 + 4 * cw, yb + ch + 4), color=S.RED, lw=1.8, zorder=8)
S.label(ax, x0 + 4 * cw, 15.5, "块边界", fs=8.4, color=S.RED)

# 两侧的样本分组
S.arrow(ax, (x0 + 0.5, 45), (x0 + 4 * cw - 1.5, 45), color=S.DEEP, lw=0.9, style="<|-|>")
S.arrow(ax, (x0 + 4 * cw + 1.5, 45), (x0 + 8 * cw - 0.5, 45), color=S.DEEP, lw=0.9, style="<|-|>")
S.label(ax, x0 + 2 * cw, 48.2, "p 侧：已解码块", fs=8.2, color=S.DEEP)
S.label(ax, x0 + 6 * cw, 48.2, "q 侧：待滤波块", fs=8.2, color=S.DEEP)

S.label(ax, 50, 7.5, "着色样本是强滤波会修改的 6 个点，p3 与 q3 只参与计算",
        fs=8.2, color=S.GRAY)

S.save(fig, "pro", "ch09", "fig09-1.png")
