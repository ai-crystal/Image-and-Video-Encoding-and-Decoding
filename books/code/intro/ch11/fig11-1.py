# -*- coding: utf-8 -*-
"""图 11-1　JPEG 基线编码流程示意（9 个步骤，蛇形排布）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.7)
W, H = 27.0, 11.0
X = [4.0, 36.5, 69.0]
Y = [37.0, 19.5, 2.0]

row1 = [("颜色转换\nRGB → YCbCr", S.DEEP_BG),
        ("色度抽样\n4:2:0", S.BG),
        ("8×8 分块\n电平偏移 -128", S.BG)]
row2 = [("二维 DCT\n$F=CXC^{\\mathsf{T}}$", S.BG),
        ("量化\n除以量化表取整", S.GOLD_L),
        ("zigzag 扫描\n排成一维序列", S.BG)]
row3 = [("DC 差分\nAC 记游程", S.BG),
        ("霍夫曼编码\n写入比特", S.BG),
        ("JPEG 码流", S.DEEP_BG)]

for x, (t, c) in zip(X, row1):
    S.box(ax, x, Y[0], W, H, t, fc=c, ec=S.DEEP, tc=S.INK, fs=8.6)
# 第二行从右往左
for x, (t, c) in zip([X[2], X[1], X[0]], row2):
    S.box(ax, x, Y[1], W, H, t, fc=c, ec=S.DEEP, tc=S.INK, fs=8.6)
for x, (t, c) in zip(X, row3):
    S.box(ax, x, Y[2], W, H, t, fc=c, ec=S.DEEP, tc=S.INK, fs=8.6)

# 第一行：左 -> 右
for i in range(2):
    S.arrow(ax, (X[i] + W, Y[0] + H / 2), (X[i + 1], Y[0] + H / 2), color=S.DEEP)
# 第一行末端向下进入第二行右端
S.arrow(ax, (X[2] + W / 2, Y[0]), (X[2] + W / 2, Y[1] + H), color=S.DEEP)
# 第二行：右 -> 左
for i in [2, 1]:
    S.arrow(ax, (X[i], Y[1] + H / 2), (X[i - 1] + W, Y[1] + H / 2), color=S.DEEP)
# 第二行末端向下进入第三行左端
S.arrow(ax, (X[0] + W / 2, Y[1]), (X[0] + W / 2, Y[2] + H), color=S.DEEP)
# 第三行：左 -> 右
for i in range(2):
    S.arrow(ax, (X[i] + W, Y[2] + H / 2), (X[i + 1], Y[2] + H / 2), color=S.DEEP)

S.save(fig, "intro", "ch11", "fig11-1.png")
