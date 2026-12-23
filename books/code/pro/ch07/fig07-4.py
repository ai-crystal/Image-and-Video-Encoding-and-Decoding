# -*- coding: utf-8 -*-
"""图 7-4 MDCT 的快速算法链与各段定点位宽（2048 点长块落到 512 点复数 FFT）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 2.9, xlim=(0, 100), ylim=(0, 50))

names = [
    ("加窗\n$w(n)$ 查表", "16 位输入"),
    ("时域折叠\n2048 → 1024", "纯加减"),
    ("预旋转\nQ15 旋转因子", "32 位乘加\n右移 15 位"),
    ("复数 FFT\n512 点", "32 位累加"),
    ("后旋转\n1024 个系数", "系数送量化"),
]
x0, w, h, y = 2.0, 16.0, 17.0, 27.0
gap = (100 - 2 * x0 - 5 * w) / 4.0
for i, (name, note) in enumerate(names):
    x = x0 + i * (w + gap)
    fc = S.DEEP_BG if i % 2 == 0 else S.BG
    S.box(ax, x, y, w, h, name, fc=fc, ec=S.DEEP_L, fs=8.4)
    S.label(ax, x + w / 2, y - 5.0, note, fs=7.9, color=S.GRAY)
    if i < 4:
        S.arrow(ax, (x + w + 0.4, y + h / 2), (x + w + gap - 0.4, y + h / 2),
                color=S.DEEP, lw=1.1)

S.label(ax, 50, 11.5, "逆变换反向走同一条链：后旋转 → IFFT → 预旋转 → 展开 → 加窗重叠相加",
        fs=8.0, color=S.INK)
S.label(ax, 50, 4.5, "折叠之前先乘窗；窗系数与旋转因子都来自标准或规范给出的表",
        fs=8.0, color=S.GRAY)

S.save(fig, "pro", "ch07", "fig07-4.png")
