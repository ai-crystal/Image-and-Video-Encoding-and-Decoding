# -*- coding: utf-8 -*-
"""图 12-1　视频编码标准时间线（纵轴为年份，方块分属 ITU-T 与 ISO/MPEG 两条路线）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 4.4)

rows = [
    ("1984", "H.120　CCITT，第一个数字视频编码标准", S.DEEP_BG, S.DEEP),
    ("1990", "H.261　ISDN 可视电话，p×64 kbit/s", S.DEEP_BG, S.DEEP),
    ("1993", "MPEG-1　ISO/IEC 11172，CD-ROM 上 1.5 Mbit/s", S.GOLD_L, S.GOLD),
    ("1994", "MPEG-2 / H.262　数字电视与 DVD，档次与级别", S.GOLD_L, S.GOLD),
    ("1996", "H.263　半像素运动补偿、PB 帧", S.DEEP_BG, S.DEEP),
    ("1999", "MPEG-4 Part 2　对象与形状编码", S.GOLD_L, S.GOLD),
    ("2003", "H.264/AVC　JVT 联合制定，NAL 与 CABAC", S.DEEP_BG, S.DEEP),
    ("2013", "HEVC/H.265　四叉树划分，CTU 最大 64×64", S.DEEP_BG, S.DEEP),
    ("2020", "VVC/H.266　QTMT 划分，67 种帧内模式", S.DEEP_BG, S.DEEP),
]

AX = 11.0
top, step = 45.0, 5.0
S.arrow(ax, (AX, 1.5), (AX, 47.6), color=S.GRAY, lw=1.0, mutation=11)
for i, (year, text, fc, ec) in enumerate(rows):
    y = top - i * step
    ax.plot([AX], [y], marker="o", markersize=4.2, color=ec, zorder=5)
    S.label(ax, AX - 1.6, y, year, fs=8.6, color=S.INK, ha="right")
    S.box(ax, 15.0, y - 2.0, 82.0, 4.0, text, fc=fc, ec=ec, tc=S.INK,
          fs=8.4, ha="left", rounded=0.8)

S.label(ax, 96.0, 48.6, "年份", fs=8.2, color=S.GRAY, ha="right")
S.save(fig, "intro", "ch12", "fig12-1.png")
