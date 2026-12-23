# -*- coding: utf-8 -*-
"""图 20-1  端到端图像压缩的编解码通路（上：编码自左向右，下：解码自右向左）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.1)

S.label(ax, 3, 46.5, "编码端：分析变换、量化与熵编码", fs=8.2, ha="left",
        weight="bold")
enc = [
    (3, 11, "输入\n$x$", S.DEEP_BG, S.DEEP, S.INK),
    (17, 13, "分析变换\n$g_a$", S.DEEP_BG, S.DEEP, S.INK),
    (33, 9, "$y$", S.BG, S.GRAY, S.INK),
    (45, 11, "取整\n$Q$", S.DEEP_BG, S.DEEP, S.INK),
    (59, 8, "$\\hat{y}$", S.BG, S.GRAY, S.INK),
    (70, 13, "熵编码\nrANS", S.DEEP_L, S.DEEP, S.WHITE),
    (86, 11, "码流", S.DEEP_BG, S.DEEP, S.INK),
]
for x, w, txt, fc, ec, tc in enc:
    S.box(ax, x, 31, w, 12, txt, fc=fc, ec=ec, tc=tc, fs=8.2)
for i in range(len(enc) - 1):
    x0 = enc[i][0] + enc[i][1]
    S.arrow(ax, (x0 + 0.3, 37), (enc[i + 1][0] - 0.3, 37), color=S.DEEP,
            lw=1.0, mutation=8)

S.arrow(ax, (91.5, 30.7), (91.5, 23.3), color=S.GOLD, lw=1.1)
S.label(ax, 89.8, 27, "比特", fs=8.0, color=S.GOLD, ha="right")

S.label(ax, 3, 3.0, "解码端：熵解码与合成变换", fs=8.2, ha="left",
        weight="bold")
dec = [
    (86, 11, "码流", S.DEEP_BG, S.DEEP, S.INK),
    (70, 13, "熵解码\nrANS", S.DEEP_L, S.DEEP, S.WHITE),
    (59, 8, "$\\hat{y}$", S.BG, S.GRAY, S.INK),
    (45, 12, "合成变换\n$g_s$", S.DEEP_BG, S.DEEP, S.INK),
    (30, 11, "重建\n$\\hat{x}$", S.DEEP_BG, S.DEEP, S.INK),
    (3, 23, "失真 $d(x,\\hat{x})$", S.GOLD_L, S.GOLD, S.INK),
]
for x, w, txt, fc, ec, tc in dec:
    S.box(ax, x, 11, w, 12, txt, fc=fc, ec=ec, tc=tc, fs=8.2)
for i in range(len(dec) - 1):
    S.arrow(ax, (dec[i][0] - 0.3, 17), (dec[i + 1][0] + dec[i + 1][1] + 0.3, 17),
            color=S.DEEP, lw=1.0, mutation=8)

# 输入直接送去计算失真
S.arrow(ax, (8.5, 30.7), (8.5, 23.3), color=S.GOLD, lw=1.0, ls=(0, (3, 2)),
        mutation=8)

S.save(fig, "pro", "ch20", "fig20-1.png")
