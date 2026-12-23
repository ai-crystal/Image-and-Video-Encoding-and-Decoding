# -*- coding: utf-8 -*-
"""图 16-3　HEVC 与 VVC 的参数集层次与引用关系（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 2.95)

# 顶层三个参数集
S.box(ax, 3, 34, 27, 9, "VPS\n视频参数集", fc=S.DEEP_BG, ec=S.DEEP)
S.box(ax, 37, 34, 27, 9, "SPS\n序列参数集", fc="white", ec=S.DEEP_L)
S.box(ax, 71, 34, 27, 9, "PPS\n图像参数集", fc="white", ec=S.DEEP_L)

S.arrow(ax, (30, 38.5), (37, 38.5), color=S.DEEP)
S.label(ax, 33.5, 41.4, "引用", fs=8.0, color=S.DEEP)
S.arrow(ax, (64, 38.5), (71, 38.5), color=S.DEEP)
S.label(ax, 67.5, 41.4, "引用", fs=8.0, color=S.DEEP)

# 片与 APS
S.box(ax, 3, 19, 27, 9, "APS 适配参数集\nALF、LMCS 等", fc=S.GOLD_L, ec=S.GOLD, fs=8.2)
S.box(ax, 50, 19, 34, 9, "片头 slice header", fc="white", ec=S.DEEP_L)
S.box(ax, 50, 4.5, 34, 9, "片数据：CU 级语法", fc="white", ec=S.DEEP_L)

S.arrow(ax, (83, 34), (80, 28.4), color=S.DEEP)
S.label(ax, 88.0, 31.0, "pps id", fs=8.0, color=S.DEEP)
S.arrow(ax, (30, 23.5), (50, 23.5), color=S.GOLD, ls="--")
S.label(ax, 40.0, 25.8, "aps id", fs=8.0, color=S.GOLD)
S.arrow(ax, (67, 19), (67, 13.9), color=S.DEEP)

# 左下角注释
S.label(ax, 3, 10.5, "NAL 单元头 2 字节，", fs=8.2, color=S.GRAY, ha="left")
S.label(ax, 3, 6.2, "含 layer id 与 temporal id", fs=8.2, color=S.GRAY, ha="left")

S.save(fig, "pro", "ch16", "fig16-3.png")
