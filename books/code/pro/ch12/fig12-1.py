# -*- coding: utf-8 -*-
"""图 12-1  AMVP 与 Merge 的空间候选位置（HEVC/VVC 的邻块命名）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.3)

w, h = 15, 14
x0, y0 = 36, 15          # 当前块左下角

def cell(x, y, name, note, fc=S.BG, ec=S.DEEP_L, tc=S.INK):
    S.box(ax, x, y, w, h, "", fc=fc, ec=ec, tc=tc)
    S.label(ax, x + w / 2, y + h * 0.66, name, fs=8.6, weight="bold", color=tc)
    S.label(ax, x + w / 2, y + h * 0.30, note, fs=8.0, color=S.GRAY)

# 上一行：B2 左上、B1 上、B0 右上
cell(x0 - w, y0 + h, "B2", "左上")
cell(x0, y0 + h, "B1", "上")
cell(x0 + w, y0 + h, "B0", "右上")
# 同一行：A1 左；当前块
cell(x0 - w, y0, "A1", "左")
S.box(ax, x0, y0, w, h, "", fc=S.GOLD_L, ec=S.GOLD)
S.label(ax, x0 + w / 2, y0 + h * 0.60, "当前块", fs=8.6, weight="bold", color=S.INK)
S.label(ax, x0 + w / 2, y0 + h * 0.26, "8×8", fs=8.0, color=S.GRAY)
# 下一行：A0 左下
cell(x0 - w, y0 - h, "A0", "左下")

S.label(ax, 78, 41, "空间候选", fs=8.4, color=S.DEEP)
S.label(ax, 78, 33, "A1、B1 先入表\nA0、B0、B2 依次补充\n重复项被剪除", fs=8.2, color=S.GRAY)
S.label(ax, 78, 19, "时域候选", fs=8.4, color=S.DEEP)
S.label(ax, 78, 11, "参考帧同位块\n按 POC 距离缩放", fs=8.2, color=S.GRAY)

S.save(fig, "pro", "ch12", "fig12-1.png")
