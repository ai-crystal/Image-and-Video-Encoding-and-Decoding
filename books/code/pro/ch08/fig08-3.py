# -*- coding: utf-8 -*-
"""图 8-3  JPEG 2000 编码流程框图（分块→分量变换→小波→量化→EBCOT→码流组织）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.6, 3.0, xlim=(0, 100), ylim=(0, 50))

w, h = 22, 13
y1, y2 = 30, 6
xs = [2, 26.5, 51, 75.5]

row1 = [("输入图像", S.BG, S.GRAY),
        ("分块 tile", S.BG, S.GRAY),
        ("分量变换\nRCT / ICT", S.DEEP_BG, S.DEEP),
        ("小波分解\n5/3 或 9/7", S.DEEP_BG, S.DEEP)]
row2 = [("量化\n标量、死区", S.GOLD_L, S.GOLD),
        ("EBCOT\n位平面 + MQ", S.GOLD_L, S.GOLD),
        ("码流组织\n质量层 / 分辨率", S.GOLD_L, S.GOLD),
        ("码流", S.BG, S.GRAY)]

for i, (t, fc, ec) in enumerate(row1):
    S.box(ax, xs[i], y1, w, h, t, fc=fc, ec=ec, fs=8.4)
for i, (t, fc, ec) in enumerate(row2):
    S.box(ax, xs[i], y2, w, h, t, fc=fc, ec=ec, fs=8.4)

ym1 = y1 + h / 2
ym2 = y2 + h / 2
for i in range(3):
    S.arrow(ax, (xs[i] + w, ym1), (xs[i + 1], ym1), color=S.DEEP, lw=1.0)
    S.arrow(ax, (xs[i] + w, ym2), (xs[i + 1], ym2), color=S.GOLD, lw=1.0)

# 换行：第 4 个方框底部绕回第 2 行左端
x_tail = xs[3] + w / 2
y_mid = (y1 + y2 + h) / 2
S.line(ax, (x_tail, y1), (x_tail, y_mid), color=S.DEEP, lw=1.0)
S.line(ax, (x_tail, y_mid), (xs[0] + w / 2, y_mid), color=S.DEEP, lw=1.0)
S.arrow(ax, (xs[0] + w / 2, y_mid), (xs[0] + w / 2, y2 + h), color=S.DEEP, lw=1.0)

S.label(ax, 50, 45.5, "变换域编码：先在频域把小波系数组织成码块，再做位平面编码",
        fs=8.2, color=S.GRAY)

S.save(fig, "pro", "ch08", "fig08-3.png")
