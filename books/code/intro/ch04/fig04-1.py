# -*- coding: utf-8 -*-
"""图 4-1　混合编码器框图：预测、变换、量化、熵编码，以及编码器内嵌的本地解码环路。"""
import sys
from pathlib import Path

from matplotlib.patches import Circle

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.7)

H = 8.0
# 上排：前向通路
S.box(ax, 1, 37, 12, H, "输入图像\n当前块", fc=S.BG, ec=S.DEEP, fs=8.4)
S.box(ax, 22, 37, 12, H, "变换\nDCT 类", fc=S.BG, ec=S.DEEP, fs=8.4)
S.box(ax, 38, 37, 12, H, "量化", fc=S.GOLD_L, ec=S.GOLD, fs=8.4)
S.box(ax, 54, 37, 12, H, "熵编码", fc=S.BG, ec=S.DEEP, fs=8.4)
S.box(ax, 70, 37, 18, H, "码流", fc=S.DEEP_BG, ec=S.DEEP, fs=8.4)
for xc, lab in [(18, "-"), (18, "+")]:
    pass

# 减法器与加法器
for cy, sym in [(41, "-"), (13, "+")]:
    ax.add_patch(Circle((18, cy), 2.3, facecolor="white", edgecolor=S.DEEP,
                        linewidth=0.9, zorder=4))
    S.label(ax, 18, cy, sym, fs=11.0, color=S.DEEP, weight="bold", zorder=6)

# 本地解码环路
S.box(ax, 4, 24, 12, H, "预测\n帧内/帧间", fc=S.DEEP_BG, ec=S.DEEP, fs=8.4)
S.box(ax, 1, 9, 12, H, "重建图像\n参考缓存", fc=S.BG, ec=S.DEEP, fs=8.4)
S.box(ax, 22, 9, 12, H, "反变换", fc=S.BG, ec=S.DEEP, fs=8.4)
S.box(ax, 38, 9, 12, H, "反量化", fc=S.GOLD_L, ec=S.GOLD, fs=8.4)

# 前向箭头
S.arrow(ax, (13, 41), (15.6, 41))
S.arrow(ax, (20.4, 41), (22, 41))
S.arrow(ax, (34, 41), (38, 41))
S.arrow(ax, (50, 41), (54, 41))
S.arrow(ax, (66, 41), (70, 41))
S.arrow(ax, (44, 37), (44, 17), color=S.GOLD)

# 环路箭头
S.arrow(ax, (38, 13), (34, 13), color=S.GOLD)
S.arrow(ax, (22, 13), (20.4, 13))
S.arrow(ax, (15.6, 13), (13, 13))
S.arrow(ax, (7, 17), (7, 24))
S.arrow(ax, (16, 31.5), (17.3, 38.7))
S.arrow(ax, (12.5, 24), (17.2, 15.4))

# 文字标注
S.label(ax, 21.0, 35.4, "残差", fs=8.0, color=S.GRAY)
S.label(ax, 10.0, 34.6, "预测信号", fs=8.0, color=S.GRAY)
S.label(ax, 52.0, 33.0, "量化后的系数", fs=8.0, color=S.GOLD)

# 虚线框：本地解码环路
S.rect(ax, 0.3, 5.6, 51.5, 13.6, fc="none", ec=S.GRAY, lw=0.8, ls=(0, (4, 3)))
S.label(ax, 26.0, 7.4, "本地解码环路：与解码器做同样的事", fs=8.0, color=S.GRAY)
S.label(ax, 79.0, 33.8, "唯一需要传输的数据", fs=8.0, color=S.GRAY)

S.save(fig, "intro", "ch04", "fig04-1.png")
