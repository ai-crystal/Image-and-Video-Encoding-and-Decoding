# -*- coding: utf-8 -*-
"""图 5-1　4:4:4、4:2:2、4:2:0 的亮度与色度样本位置。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

fig, ax = S.diagram(6.8, 2.9, xlim=(0, 100), ylim=(0, 50))

n = 8
step = 26.0 / (n - 1)
panels = [
    ("4:4:4", "每像素 3 个样本", "all"),
    ("4:2:2", "每像素 2 个样本", "h"),
    ("4:2:0", "每像素 1.5 个样本", "hv"),
]
x0s = [3.0, 37.0, 71.0]
y0 = 9.0

for x0, (name, note, mode) in zip(x0s, panels):
    xs = [x0 + step * i for i in range(n)]
    ys = [y0 + step * j for j in range(n)]
    # 亮度样本：小实心圆
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            ax.plot([x], [y], marker="o", ms=2.5, color=S.DEEP, zorder=3)
    # 色度样本：空心大圆（Cb、Cr 各一个，位置相同）
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            if mode == "all":
                keep = True
            elif mode == "h":
                keep = (i % 2 == 0)
            else:
                keep = (i % 2 == 0 and j % 2 == 0)
            if keep:
                ax.plot([x], [y], marker="o", ms=8.6, mfc="none", mec=S.GOLD,
                        mew=1.0, zorder=4)
    S.label(ax, x0 + 13.0, 44.2, name, fs=9.4, color=S.DEEP, weight="bold")
    S.label(ax, x0 + 13.0, 39.4, note, fs=8.2, color=S.INK)

# 图例
ax.plot([7.0], [3.4], marker="o", ms=2.8, color=S.DEEP, zorder=3)
S.label(ax, 9.6, 3.4, "亮度样本 Y", fs=8.2, ha="left")
ax.plot([33.0], [3.4], marker="o", ms=8.6, mfc="none", mec=S.GOLD, mew=1.0, zorder=4)
S.label(ax, 36.6, 3.4, "色度样本（Cb、Cr 各一个）", fs=8.2, ha="left")

S.save(fig, "intro", "ch05", "fig05-1.png")
