# -*- coding: utf-8 -*-
"""图 12-2　混合视频编码器的通用框图（含本地解码环路）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 4.0)
W, H = 18.0, 10.0
X = [2.0, 21.5, 41.0, 60.5, 80.0]
Y1, Y2, Y3 = 36.0, 19.0, 2.0

row1 = [("输入帧 $x$", S.DEEP_BG), ("残差\n$x-$预测", S.BG),
        ("变换 + 量化", S.GOLD_L), ("熵编码", S.BG), ("码流", S.DEEP_BG)]
for x, (t, c) in zip(X, row1):
    S.box(ax, x, Y1, W, H, t, fc=c, ec=S.DEEP, tc=S.INK, fs=8.6)

for x, (t, c) in zip([X[4], X[3], X[2], X[1], X[0]],
                     [("反量化", S.BG), ("反变换", S.BG), ("加法\n重建值 + 预测", S.BG),
                      ("环路滤波", S.BG), ("帧存\n参考帧", S.DEEP_BG)]):
    S.box(ax, x, Y2, W, H, t, fc=c, ec=S.DEEP, tc=S.INK, fs=8.6)

S.box(ax, X[0], Y3, W, H, "帧内预测\n运动补偿", fc=S.GREEN_L, ec=S.GREEN,
      tc=S.INK, fs=8.6)

# 第一行：左 -> 右
for i in range(4):
    S.arrow(ax, (X[i] + W, Y1 + H / 2), (X[i + 1], Y1 + H / 2), color=S.DEEP)
# 量化输出同时送进熵编码与反量化：从变换量化框底部向右绕到反量化框顶
xm = X[2] + W / 2
xq = X[4] + W / 2
S.line(ax, (xm, Y1), (xm, Y1 - 3.2), color=S.DEEP, lw=1.0)
S.line(ax, (xm, Y1 - 3.2), (xq, Y1 - 3.2), color=S.DEEP, lw=1.0)
S.arrow(ax, (xq, Y1 - 3.2), (xq, Y2 + H), color=S.DEEP)

# 第二行：右 -> 左
for i in [4, 3, 2, 1]:
    S.arrow(ax, (X[i], Y2 + H / 2), (X[i - 1] + W, Y2 + H / 2), color=S.DEEP)

# 帧存 -> 预测
S.arrow(ax, (X[0] + W / 2, Y2), (X[0] + W / 2, Y3 + H), color=S.DEEP)
# 预测值沿左侧回到减法框
S.line(ax, (X[0], Y3 + H / 2), (0.8, Y3 + H / 2), color=S.GREEN, lw=1.0)
S.line(ax, (0.8, Y3 + H / 2), (0.8, 48.6), color=S.GREEN, lw=1.0)
S.line(ax, (0.8, 48.6), (X[1] + W / 2, 48.6), color=S.GREEN, lw=1.0)
S.arrow(ax, (X[1] + W / 2, 48.6), (X[1] + W / 2, Y1 + H), color=S.GREEN)
S.label(ax, X[1] + W / 2 + 3.0, 48.7, "预测值", fs=8.2, color=S.GREEN, ha="left")

S.label(ax, 62.0, 7.0, "编码器里藏着解码器：\n反量化、反变换、加法、滤波之后的重建帧，\n与解码端手里的参考帧逐像素一致",
        fs=8.4, color=S.GRAY)
S.save(fig, "intro", "ch12", "fig12-2.png")
