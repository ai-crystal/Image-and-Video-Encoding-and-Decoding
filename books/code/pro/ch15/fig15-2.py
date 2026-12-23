# -*- coding: utf-8 -*-
"""图 15-2　解码顺序与显示顺序的差异（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 2.9)

W, H = 10.6, 7.2
step = 12.8
xs = [3.0 + step * i for i in range(7)]
ytop, ybot = 37.0, 14.0

# 解码顺序（编码端送入解码器的次序）
dec = ["I", "P", "B", "B", "P", "B", "B"]
dis = ["I", "B", "B", "P", "B", "B", "P"]
col = {"I": (S.DEEP_BG, S.DEEP), "P": (S.GREEN_L, S.GREEN), "B": (S.GOLD_L, S.GOLD)}

for i in range(7):
    fc, ec = col[dec[i]]
    S.box(ax, xs[i], ytop, W, H, dec[i], fc=fc, ec=ec, fs=9.4, weight="bold")
    fc, ec = col[dis[i]]
    S.box(ax, xs[i], ybot, W, H, dis[i], fc=fc, ec=ec, fs=9.4, weight="bold")
    S.label(ax, xs[i] + W / 2, ytop - 2.3, "解码序 %d" % i, fs=8.0, color=S.GRAY)
    S.label(ax, xs[i] + W / 2, ybot - 2.3, "显示序 %d" % i, fs=8.0, color=S.GRAY)

# 每个解码位置的帧去往哪个显示位置
dest = [0, 3, 1, 2, 6, 4, 5]
for i, d in enumerate(dest):
    S.arrow(ax, (xs[i] + W / 2, ytop - 3.4), (xs[d] + W / 2, ybot + H + 0.4),
            color=S.GRAY, lw=0.85, rad=0.0 if i == d else 0.12,
            mutation=8, shrinkA=1.0, shrinkB=1.0)

S.label(ax, 50, 47.0, "同一组图像按编码顺序传输，按显示顺序输出", fs=8.8, color=S.INK)
S.label(ax, 50, 3.2, "两个 B 帧需要等待后向参考帧，解码器要缓存一帧做重排", fs=8.4, color=S.GRAY)

S.save(fig, "pro", "ch15", "fig15-2.png")
