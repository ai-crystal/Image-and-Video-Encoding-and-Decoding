# -*- coding: utf-8 -*-
"""图 1-3　像素网格、RGB 三通道与视频帧序列示意。"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.2)

# 三个栏目的标题与分隔线
S.label(ax, 17, 46.5, "空间：像素网格", fs=8.8, color=S.DEEP, weight="bold")
S.label(ax, 50, 46.5, "颜色：R、G、B 通道", fs=8.8, color=S.DEEP, weight="bold")
S.label(ax, 82.5, 46.5, "时间：帧序列", fs=8.8, color=S.DEEP, weight="bold")
for x in (33.5, 64.5):
    S.line(ax, (x, 5), (x, 44), color=S.LGRAY, lw=0.7, ls=(0, (3, 3)))

# ---- 左：8×8 像素网格，标出一个像素 ----
cell = 3.0
x0, y0 = 5.0, 14.0
rng = np.random.default_rng(3)
patch = 120 + 70 * rng.random((8, 8))
for i in range(8):            # i：行，自上而下
    for j in range(8):
        v = int(patch[i, j])
        S.rect(ax, x0 + j * cell, y0 + (7 - i) * cell, cell, cell,
               fc=(v / 255, v / 255, v / 255), ec=S.LGRAY, lw=0.4, zorder=1)
S.rect(ax, x0 + 5 * cell, y0 + (7 - 2) * cell, cell, cell, fc=S.GOLD_L,
       ec=S.GOLD, lw=1.2, zorder=4)
S.label(ax, 17, 9.5, "1920×1080 个像素", fs=8.2, color=S.INK)
S.label(ax, 17, 5.5, "一个像素的坐标 $(i,j)$", fs=8.2, color=S.GRAY)

# ---- 中：同一小块在 R、G、B 三个通道上的灰度值 ----
c = 1.6
gx, gy = 44.0, 6.0
chans = [("R", S.RED), ("G", S.GREEN), ("B", S.DEEP)]
for k, (name, col) in enumerate(chans):
    by = gy + (2 - k) * 11.0 + 2.0
    S.label(ax, 41.0, by + 3 * c, name, fs=9.0, color=col, weight="bold")
    for i in range(6):
        for j in range(6):
            if k == 0:
                v = 0.35 + 0.6 * j / 5.0
            elif k == 1:
                v = 0.30 + 0.65 * (5 - i) / 5.0
            else:
                v = 0.85 - 0.55 * (i + j) / 10.0
            S.rect(ax, gx + j * c, by + (5 - i) * c, c, c, fc=col, ec="none",
                   lw=0, zorder=2, alpha=float(np.clip(v, 0.05, 1.0)))
    S.rect(ax, gx, by, 6 * c, 6 * c, fc="none", ec=S.GRAY, lw=0.7, zorder=3)
S.label(ax, 50, 5.5, "每个通道一张灰度图", fs=8.2, color=S.GRAY)

# ---- 右：三帧连续画面 ----
fw, fh = 8.0, 9.0
fy = 24.0
for k in range(3):
    fx = 67.0 + k * 11.5
    S.rect(ax, fx, fy, fw, fh, fc=S.BG, ec=S.DEEP, lw=0.9, zorder=1)
    S.rect(ax, fx + 0.4, fy + 0.4, fw - 0.8, 2.6, fc=S.DEEP_XL, ec="none",
           zorder=2)                                   # 地面
    S.rect(ax, fx + 1.0 + 1.9 * k, fy + 3.4, 2.4, 2.4, fc=S.GOLD_L,
           ec=S.GOLD, lw=0.7, zorder=3)                # 向右移动的方块
    S.label(ax, fx + fw / 2, fy - 3.0, "帧 $t%s$" % ("" if k == 0 else "{+}%d" % k), fs=8.0, color=S.INK)
    if k < 2:
        S.arrow(ax, (fx + fw + 0.4, fy + fh / 2), (fx + 11.5 - 0.4, fy + fh / 2),
                color=S.DEEP, lw=0.9)
S.arrow(ax, (67.0, 15.5), (98.0, 15.5), color=S.GRAY, lw=0.8)
S.label(ax, 82.5, 11.5, "时间", fs=8.2, color=S.GRAY)
S.label(ax, 82.5, 6.5, "帧率 24 / 25 / 30 / 60 帧每秒", fs=8.2, color=S.GRAY)

S.save(fig, "intro", "ch01", "fig01-3.png")
