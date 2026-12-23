# -*- coding: utf-8 -*-
"""图 16-2　VVC 的 QTMT 划分示例（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 3.0)

x0, y0, SZ = 6.0, 10.0, 32.0          # 64×64 块，半单位一个像素
S.rect(ax, x0, y0, SZ, SZ, fc=S.DEEP_BG, ec=S.DEEP, lw=1.4, zorder=5)

# 根节点：垂直二叉
xmid = x0 + SZ / 2
S.line(ax, (xmid, y0), (xmid, y0 + SZ), color=S.DEEP, lw=1.2, zorder=6)

# 左半 32×64：水平三叉（1/4、1/2、1/4）
S.line(ax, (x0, y0 + SZ / 4), (xmid, y0 + SZ / 4), color=S.GOLD, lw=1.2, zorder=6)
S.line(ax, (x0, y0 + 0.75 * SZ), (xmid, y0 + 0.75 * SZ), color=S.GOLD, lw=1.2, zorder=6)
S.label(ax, x0 + SZ / 4, y0 + 0.875 * SZ, "32×16", fs=8.2, color=S.INK)
S.label(ax, x0 + SZ / 4, y0 + 0.5 * SZ, "32×32", fs=8.2, color=S.INK)
S.label(ax, x0 + SZ / 4, y0 + 0.125 * SZ, "32×16", fs=8.2, color=S.INK)

# 右半 32×64：水平二叉 → 两个 32×32
S.line(ax, (xmid, y0 + SZ / 2), (x0 + SZ, y0 + SZ / 2), color=S.DEEP, lw=1.2, zorder=6)
S.label(ax, xmid + SZ / 4, y0 + 0.75 * SZ, "32×32", fs=8.2, color=S.INK)

# 右下的 32×32：四叉 → 四个 16×16
qx, qy, qs = xmid, y0, SZ / 2
S.rect(ax, qx, qy, qs, qs, fc="#D3EBE8", ec=S.TEAL, lw=1.0, zorder=5)
S.line(ax, (qx + qs / 2, qy), (qx + qs / 2, qy + qs), color=S.TEAL, lw=1.1, zorder=6)
S.line(ax, (qx, qy + qs / 2), (qx + qs, qy + qs / 2), color=S.TEAL, lw=1.1, zorder=6)

S.label(ax, x0 + SZ / 2, y0 + SZ + 3.2, "64×64 块的一个划分示例", fs=8.8, color=S.INK)

# 右侧文字说明（与左侧颜色对应）
lines = [
    ("蓝线：二叉（BT），竖向或横向", S.DEEP),
    ("赭金线：水平三叉（TT），比例 1/4、1/2、1/4", S.GOLD),
    ("青绿线：四叉（QT），只用于正方形块", S.TEAL),
]
yy = 41.0
for txt, c in lines:
    S.label(ax, 43.0, yy, txt, fs=8.2, color=c, ha="left")
    yy -= 6.0

path = [
    "根节点 64×64 先做垂直二叉，得两个 32×64",
    "左侧 32×64 做水平三叉：32×16、32×32、32×16",
    "右侧 32×64 做水平二叉：两个 32×32",
    "右下 32×32 再做四叉：四个 16×16（青绿小格）",
]
yy = 21.0
for txt in path:
    S.label(ax, 43.0, yy, txt, fs=8.2, color=S.GRAY, ha="left")
    yy -= 5.6

S.save(fig, "pro", "ch16", "fig16-2.png")
