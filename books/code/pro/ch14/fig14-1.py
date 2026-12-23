# -*- coding: utf-8 -*-
"""图 14-1  二进制 CABAC 与 AV1 多符号区间编码的流程对照（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.3)

w, h = 22, 14
xs = [2, 27, 52, 77]

row1 = ["语法元素\n二值化成 N 个 bin", "逐个 bin 查上下文\n取 64 状态", "区间更新\n查表切出 rLPS", "重归一化\n逐位移出 1 位"]
row2 = ["一个多值符号\n字母表 2～16", "查 CDF\n15 位累积分布", "区间更新\n一次切出该符号", "重归一化\n按字节写入缓冲"]

for x, t in zip(xs, row1):
    S.box(ax, x, 29, w, h, t, fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.2)
for x, t in zip(xs, row2):
    S.box(ax, x, 7, w, h, t, fc=S.GREEN_L, ec=S.GREEN, fs=8.2)

for i in range(3):
    S.arrow(ax, (xs[i] + w + 0.3, 29 + h / 2), (xs[i + 1] - 0.3, 29 + h / 2))
    S.arrow(ax, (xs[i] + w + 0.3, 7 + h / 2), (xs[i + 1] - 0.3, 7 + h / 2))

S.label(ax, 2, 46.5, "二进制 CABAC：一个语法元素要循环 N 轮，每轮一个 bin", fs=8.4, color=S.DEEP,
        ha="left")
S.label(ax, 2, 25.0, "每轮：查上下文、读状态、移位，串行依赖", fs=8.0, color=S.GRAY, ha="left")
S.label(ax, 2, 46.5 - 42.0, "多符号区间编码：一个语法元素只用一轮，CDF 直接切出符号", fs=8.4,
        color=S.GREEN, ha="left")

S.save(fig, "pro", "ch14", "fig14-1.png")
