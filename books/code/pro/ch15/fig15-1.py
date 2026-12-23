# -*- coding: utf-8 -*-
"""图 15-1　H.264/AVC 码流的层级结构（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 3.45)

# 顶层：码流
S.box(ax, 24, 41, 52, 7, "码流：有序的 NAL 单元序列", fc=S.DEEP_BG, ec=S.DEEP, fs=9.0, weight="bold")

# 总线与四个一级分支
S.line(ax, (50, 41), (50, 38.6), color=S.DEEP, lw=1.0)
S.line(ax, (12.5, 38.6), (86.5, 38.6), color=S.DEEP, lw=1.0)
for x in (12.5, 36.0, 60.5, 86.5):
    S.arrow(ax, (x, 38.6), (x, 37.1), color=S.DEEP)

S.box(ax, 2, 29, 21, 8, "SPS\n序列参数集", fc="white", ec=S.DEEP_L)
S.box(ax, 25.5, 29, 21, 8, "PPS\n图像参数集", fc="white", ec=S.DEEP_L)
S.box(ax, 49, 29, 23, 8, "片 Slice\n一组宏块", fc=S.DEEP_BG, ec=S.DEEP_L)
S.box(ax, 75, 29, 23, 8, "SEI\n补充增强信息", fc="white", ec=S.DEEP_L)

# 片的分支
S.arrow(ax, (55, 29), (55, 25.4), color=S.DEEP)
S.arrow(ax, (66, 29), (84, 25.4), color=S.DEEP)
S.box(ax, 44, 17.8, 22, 7.4, "片头 slice header", fc="white", ec=S.DEEP_L)
S.box(ax, 70, 17.8, 28, 7.4, "宏块数据", fc="white", ec=S.DEEP_L)

# 宏块序列
S.arrow(ax, (84, 17.8), (84, 13.8), color=S.DEEP)
for i in range(4):
    S.box(ax, 70.5 + 6.5 * i, 5.6, 6.0, 8.0, "MB", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.4)
S.label(ax, 80, 2.6, "每格是一个 16×16 宏块", fs=8.4, color=S.GRAY)

# 参数集的引用关系
S.arrow(ax, (12.5, 29), (43.5, 22.6), color=S.GOLD, ls="--")
S.arrow(ax, (36.0, 29), (43.5, 19.4), color=S.GOLD, ls="--")
S.label(ax, 23, 22.0, "按 ID 引用参数集", fs=8.4, color=S.GOLD)
S.label(ax, 3, 9.5, "SPS/PPS 可跨多幅图像复用；\n片头只携带所引用的参数集编号", fs=8.4, color=S.GRAY, ha="left")

S.save(fig, "pro", "ch15", "fig15-1.png")
