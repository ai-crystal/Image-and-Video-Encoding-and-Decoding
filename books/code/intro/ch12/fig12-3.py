# -*- coding: utf-8 -*-
"""图 12-3　一个图像组内各帧的显示顺序与解码顺序。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.1)
W, H, GAP = 11.0, 9.0, 1.4
X0 = 8.0
Y_DISP, Y_DEC = 35.0, 19.0

display = [("I0", "I"), ("B1", "B"), ("B2", "B"), ("P3", "P"),
           ("B4", "B"), ("B5", "B"), ("P6", "P")]
decode = ["I0", "P3", "B1", "B2", "P6", "B4", "B5"]

style = {"I": (S.DEEP_BG, S.DEEP), "P": (S.GOLD_L, S.GOLD), "B": (S.GREEN_L, S.GREEN)}

for i, (name, kind) in enumerate(display):
    fc, ec = style[kind]
    S.box(ax, X0 + i * (W + GAP), Y_DISP, W, H, name, fc=fc, ec=ec, tc=S.INK, fs=8.8)
    S.label(ax, X0 + i * (W + GAP) + W / 2, Y_DISP - 1.7, "第 %d 帧" % i,
            fs=8.0, color=S.GRAY)

for i, name in enumerate(decode):
    fc, ec = style[name[0]]
    S.box(ax, X0 + i * (W + GAP), Y_DEC, W, H, name, fc=fc, ec=ec, tc=S.INK, fs=8.8)

S.label(ax, 4.0, Y_DISP + H / 2, "显示\n顺序", fs=8.4, color=S.INK)
S.label(ax, 4.0, Y_DEC + H / 2, "解码\n顺序", fs=8.4, color=S.INK)

# GOP 括线
xl = X0
xr = X0 + 6 * (W + GAP) + W
yb = 12.0
S.line(ax, (xl, yb), (xr, yb), color=S.GRAY, lw=0.9)
S.line(ax, (xl, yb), (xl, yb + 2.0), color=S.GRAY, lw=0.9)
S.line(ax, (xr, yb), (xr, yb + 2.0), color=S.GRAY, lw=0.9)
S.label(ax, (xl + xr) / 2, yb - 2.8, "一个图像组 GOP：以 I 帧开始，其余帧都直接或间接参考它",
        fs=8.2, color=S.GRAY)
S.save(fig, "intro", "ch12", "fig12-3.png")
