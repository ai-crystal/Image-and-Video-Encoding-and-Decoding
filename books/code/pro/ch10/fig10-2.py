# -*- coding: utf-8 -*-
"""图 10-2  LFNST 的结构：低频系数向量左乘不可分核矩阵，得到 16 个输出系数。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.6, 2.7, xlim=(0, 100), ylim=(0, 50))

w, h = 24, 13
x1, x2, x3 = 2, 37, 72
rows = [(30, "4×4 块\n16 个低频系数", "16×16 核\n$y=M^{\\mathsf{T}}x$"),
        (8, "8×8 块\n左上 48 个系数", "48×16 核\n$y=M^{\\mathsf{T}}x$")]

for y, left, mid in rows:
    S.box(ax, x1, y, w, h, left, fc=S.DEEP_BG, ec=S.DEEP, fs=8.4)
    S.box(ax, x2, y, w, h, mid, fc=S.GOLD_L, ec=S.GOLD, fs=8.4)
    S.box(ax, x3, y, w, h, "16 个输出\n重排为 4×4", fc=S.BG, ec=S.GRAY, fs=8.4)
    ym = y + h / 2
    S.arrow(ax, (x1 + w, ym), (x2, ym), color=S.DEEP, lw=1.0)
    S.arrow(ax, (x2 + w, ym), (x3, ym), color=S.GOLD, lw=1.0)

S.label(ax, 50, 47.5, "两种尺寸共用同一套结构：输入是主变换的低频系数，输出固定为 16 个",
        fs=8.2, color=S.GRAY)
S.label(ax, 50, 2.2, "8×8 情形去掉右下 4×4，剩下的 48 个系数按扫描顺序排成列向量",
        fs=8.0, color=S.GRAY)

S.save(fig, "pro", "ch10", "fig10-2.png")
