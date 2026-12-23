# -*- coding: utf-8 -*-
"""图 20-3  超先验与因果上下文共同决定主隐变量的熵模型（结构示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.1)

S.label(ax, 3, 48.2, "超先验分支（侧信息）", fs=8.2, ha="left", weight="bold")
row1 = [
    (3, 10, "$y$", S.BG, S.GRAY, S.INK),
    (17, 14, "超先验分析\n$h_a$", S.DEEP_BG, S.DEEP, S.INK),
    (35, 9, "$z$", S.BG, S.GRAY, S.INK),
    (48, 12, "取整", S.DEEP_BG, S.DEEP, S.INK),
    (64, 10, "$\\hat{z}$", S.BG, S.GRAY, S.INK),
    (78, 17, "超先验合成\n$h_s$", S.DEEP_BG, S.DEEP, S.INK),
]
for x, w, txt, fc, ec, tc in row1:
    S.box(ax, x, 37, w, 9.0, txt, fc=fc, ec=ec, tc=tc, fs=8.2)
for i in range(len(row1) - 1):
    x0 = row1[i][0] + row1[i][1]
    S.arrow(ax, (x0 + 0.3, 41.5), (row1[i + 1][0] - 0.3, 41.5), color=S.DEEP,
            lw=1.0, mutation=8)

S.label(ax, 3, 33.0, "主分支：逐个符号的条件分布", fs=8.2, ha="left",
        weight="bold")
S.box(ax, 3, 22, 10, 8.0, "$\\hat{y}$", fc=S.BG, ec=S.GRAY, fs=8.2)
S.box(ax, 17, 22, 38, 8.0, "掩码卷积（只看已解码的 $\\hat{y}_{<i}$）",
      fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)
S.box(ax, 59, 22, 11, 8.0, "$c_i$", fc=S.BG, ec=S.GRAY, fs=8.2)
S.arrow(ax, (13.3, 26), (16.7, 26), color=S.DEEP, lw=1.0, mutation=8)
S.arrow(ax, (55.3, 26), (58.7, 26), color=S.DEEP, lw=1.0, mutation=8)

S.box(ax, 56, 4, 40, 9.5, "条件高斯 $p(\\hat{y}_i \\mid \\hat{z}, c_i)$\n离散化 → 整数 CDF",
      fc=S.GOLD_L, ec=S.GOLD, fs=8.2)
S.box(ax, 30, 4, 18, 9.5, "rANS 编码", fc=S.DEEP_L, ec=S.DEEP, tc=S.WHITE,
      fs=8.2)
S.box(ax, 3, 4, 18, 9.5, "主码流", fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)
S.arrow(ax, (55.7, 8.8), (48.3, 8.8), color=S.DEEP, lw=1.0, mutation=8)
S.arrow(ax, (29.7, 8.8), (21.3, 8.8), color=S.DEEP, lw=1.0, mutation=8)

# 三个条件输入汇入熵模型
S.arrow(ax, (73, 36.7), (73, 13.8), color=S.DEEP, lw=1.0, mutation=8)
S.arrow(ax, (86.5, 36.7), (86.5, 13.8), color=S.DEEP, lw=1.0, mutation=8)
S.arrow(ax, (64.5, 21.7), (64.5, 13.8), color=S.DEEP, lw=1.0, mutation=8)
S.label(ax, 87.8, 25.0, "$\\hat{\\sigma}_i,\\ \\hat{\\mu}_i$", fs=8.2, ha="left")
S.arrow(ax, (8, 21.7), (34, 13.8), color=S.DEEP, lw=1.0, mutation=8)

S.save(fig, "pro", "ch20", "fig20-3.png")
