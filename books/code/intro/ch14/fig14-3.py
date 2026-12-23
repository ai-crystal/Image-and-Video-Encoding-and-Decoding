# -*- coding: utf-8 -*-
"""图 14-3　VVC 与 AV1 的工具地图：按预测、变换与量化、熵编码、环路滤波四类对照。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 4.2)

COL = [(1.0, 15.0), (18.0, 39.0), (60.0, 39.0)]
H = 8.4
y_head = 41.0
S.box(ax, COL[1][0], y_head, COL[1][1], 6.5, "VVC / H.266", fc=S.DEEP, ec=S.DEEP,
      tc="white", fs=8.8, weight="bold")
S.box(ax, COL[2][0], y_head, COL[2][1], 6.5, "AV1", fc=S.GOLD, ec=S.GOLD,
      tc="white", fs=8.8, weight="bold")

rows = [
    ("预测",
     "仿射、GPM、CIIP、MMVD\n67 种帧内，MIP、CCLM",
     "仿射、全局运动、复合预测\n角度微调、调色板、块内拷贝"),
    ("变换与量化",
     "MTS（DCT-II、DST-VII、\nDCT-VIII）、LFNST、SBT",
     "DCT、ADST 组合与翻转\n按块自适应变换、量化矩阵"),
    ("熵编码",
     "CABAC，上下文与\n二值化做得更细",
     "多符号算术编码\n上下文按邻域设计"),
    ("环路滤波",
     "去块滤波、ALF、LMCS",
     "去块滤波、CDEF、\n环路恢复"),
]

y = 32.0
for name, vvc, av1 in rows:
    S.box(ax, COL[0][0], y, COL[0][1], H, name, fc=S.BG, ec=S.DEEP_L, tc=S.INK, fs=8.6)
    S.box(ax, COL[1][0], y, COL[1][1], H, vvc, fc=S.DEEP_BG, ec=S.DEEP_L, tc=S.INK,
          fs=8.2)
    S.box(ax, COL[2][0], y, COL[2][1], H, av1, fc=S.GOLD_L, ec=S.GOLD, tc=S.INK,
          fs=8.2)
    y -= H + 1.8

S.save(fig, "intro", "ch14", "fig14-3.png")
