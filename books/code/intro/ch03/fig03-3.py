# -*- coding: utf-8 -*-
"""图 3-3　4:2:0 色度抽样的样本位置：亮度 8×8 个样本，每个色度通道 4×4 个样本。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.0)

# 左：亮度 8×8
cl = 2.6
lx, ly = 6.0, 16.0
for i in range(8):
    for j in range(8):
        cx = lx + (j + 0.5) * cl
        cy = ly + (7 - i + 0.5) * cl
        hit = (2 <= i <= 3) and (2 <= j <= 3)
        ax.plot([cx], [cy], "o", ms=4.2 if not hit else 5.0,
                color=S.GOLD if hit else S.DEEP, zorder=4)
S.rect(ax, lx, ly, 8 * cl, 8 * cl, fc="none", ec=S.LGRAY, lw=0.6, zorder=1)
S.rect(ax, lx + 2 * cl, ly + 4 * cl, 2 * cl, 2 * cl, fc=S.GOLD_L, ec=S.GOLD,
       lw=1.0, zorder=2, alpha=0.7)
S.label(ax, lx + 4 * cl, 39.5, "亮度 $Y$：8×8 = 64 个样本", fs=8.6, color=S.DEEP,
        weight="bold")
S.label(ax, lx + 4 * cl, 12.0, "每个像素一个样本", fs=8.2, color=S.GRAY)

# 右：色度 4×4，每个样本对应左边一个 2×2 块
cr = 5.2
rx, ry = 48.0, 16.0
for i in range(4):
    for j in range(4):
        cx = rx + (j + 0.5) * cr
        cy = ry + (3 - i + 0.5) * cr
        hit = (i == 1) and (j == 1)
        S.rect(ax, cx - 1.15, cy - 1.15, 2.3, 2.3,
               fc=S.GOLD if hit else S.TEAL, ec="none", zorder=4, alpha=0.9)
S.rect(ax, rx, ry, 4 * cr, 4 * cr, fc="none", ec=S.LGRAY, lw=0.6, zorder=1)
S.label(ax, rx + 2 * cr, 39.5, "色度 $C_b$、$C_r$：各 4×4 = 16 个样本",
        fs=8.6, color=S.TEAL, weight="bold")
S.label(ax, rx + 2 * cr, 12.0, "每 2×2 像素共用一个样本", fs=8.2, color=S.GRAY)

# 中间箭头
S.arrow(ax, (31.5, 26.4), (45.5, 26.4), color=S.GRAY, lw=1.0)
S.label(ax, 38.5, 29.8, "2×2\n取一个", fs=8.2, color=S.GRAY)

# 右侧统计
S.box(ax, 76.0, 16.0, 23.0, 20.0, "64 个 $Y$\n16 个 $C_b$\n16 个 $C_r$\n共 96 个样本", fc=S.BG,
      ec=S.LGRAY, tc=S.INK, fs=8.0)
S.label(ax, 87.5, 13.2, "每像素 1.5 个", fs=8.2, color=S.GRAY)

S.save(fig, "intro", "ch03", "fig03-3.png")
