# -*- coding: utf-8 -*-
"""图 15-3　H.264/AVC 宏块的划分与子划分（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 1.78, ylim=(10.8, 37.0))

W = 13.0                      # 每个 16×16 方块的边长（坐标单位）
x0 = [4.0, 22.5, 41.0, 59.5, 78.0]
ytop = 28.5
ybot = ytop - W

# 1) 16×16
S.rect(ax, x0[0], ybot, W, W, fc=S.DEEP_BG, ec=S.DEEP, lw=1.2, zorder=3)
S.label(ax, x0[0] + W / 2, ybot + W / 2, "16×16", fs=8.8, color=S.DEEP, weight="bold")

# 2) 两个 16×8
S.rect(ax, x0[1], ybot, W, W, fc=S.DEEP_BG, ec=S.DEEP, lw=1.2, zorder=3)
S.line(ax, (x0[1], ybot + W / 2), (x0[1] + W, ybot + W / 2), color=S.DEEP, lw=1.2, zorder=4)
S.label(ax, x0[1] + W / 2, ybot + 0.75 * W, "16×8", fs=8.6, color=S.DEEP)
S.label(ax, x0[1] + W / 2, ybot + 0.25 * W, "16×8", fs=8.6, color=S.DEEP)

# 3) 两个 8×16
S.rect(ax, x0[2], ybot, W, W, fc=S.DEEP_BG, ec=S.DEEP, lw=1.2, zorder=3)
S.line(ax, (x0[2] + W / 2, ybot), (x0[2] + W / 2, ybot + W), color=S.DEEP, lw=1.2, zorder=4)
S.label(ax, x0[2] + 0.25 * W, ybot + W / 2, "8\n×\n16", fs=8.0, color=S.DEEP)
S.label(ax, x0[2] + 0.75 * W, ybot + W / 2, "8\n×\n16", fs=8.0, color=S.DEEP)

# 4) 四个 8×8
S.rect(ax, x0[3], ybot, W, W, fc=S.DEEP_BG, ec=S.DEEP, lw=1.2, zorder=3)
S.line(ax, (x0[3], ybot + W / 2), (x0[3] + W, ybot + W / 2), color=S.DEEP, lw=1.2, zorder=4)
S.line(ax, (x0[3] + W / 2, ybot), (x0[3] + W / 2, ybot + W), color=S.DEEP, lw=1.2, zorder=4)
S.label(ax, x0[3] + 0.25 * W, ybot + 0.75 * W, "8×8", fs=8.0, color=S.DEEP)
S.label(ax, x0[3] + 0.75 * W, ybot + 0.25 * W, "8×8", fs=8.0, color=S.DEEP)

# 5) 8×8 再子划分：左下象限分成四个 4×4
S.rect(ax, x0[4], ybot, W, W, fc=S.DEEP_BG, ec=S.DEEP, lw=1.2, zorder=3)
S.line(ax, (x0[4], ybot + W / 2), (x0[4] + W, ybot + W / 2), color=S.DEEP, lw=1.2, zorder=4)
S.line(ax, (x0[4] + W / 2, ybot + W / 2), (x0[4] + W / 2, ybot + W), color=S.DEEP, lw=1.2, zorder=4)
q = W / 4
S.rect(ax, x0[4], ybot, W / 2, W / 2, fc=S.GOLD_L, ec=S.GOLD, lw=1.1, zorder=3)
S.line(ax, (x0[4] + q, ybot + 0.03), (x0[4] + q, ybot + W / 2 - 0.03), color=S.GOLD, lw=1.1, zorder=4)
S.line(ax, (x0[4] + 0.03, ybot + q), (x0[4] + W / 2 - 0.03, ybot + q), color=S.GOLD, lw=1.1, zorder=4)
S.label(ax, x0[4] + 0.25 * W, ybot + 0.75 * W, "8×8", fs=8.0, color=S.DEEP)
S.label(ax, x0[4] + 0.75 * W, ybot + 0.75 * W, "8×8", fs=8.0, color=S.DEEP)
S.label(ax, x0[4] + 0.75 * W, ybot + 0.25 * W, "8×8", fs=8.0, color=S.DEEP)

# 下方标注
caps = ["不划分", "两个 16×8", "两个 8×16", "四个 8×8", "子划分到 4×4"]
for x, c in zip(x0, caps):
    S.label(ax, x + W / 2, ybot - 3.0, c, fs=8.4, color=S.GRAY)

# 上方说明
S.label(ax, 4.0, 34.3, "亮度宏块 16×16 的四种划分", fs=8.8, color=S.INK, ha="left")
S.label(ax, 47.0, 34.3, "8×8 可再分为 8×4、4×8、4×4", fs=8.4, color=S.GOLD, ha="left")

S.save(fig, "pro", "ch15", "fig15-3.png")
