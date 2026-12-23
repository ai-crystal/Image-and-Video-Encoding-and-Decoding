# -*- coding: utf-8 -*-
"""图 17-2　AV1 的编码管线（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 3.1, ylim=(2, 50))

# 第一行：前向通路
S.box(ax, 1.5, 33, 17, 9, "超级块划分\n10 种分区", fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)
S.box(ax, 21.0, 33, 20.5, 9, "预测\n帧内 / 帧间 / 复合", fc="white", ec=S.DEEP_L, fs=8.2)
S.box(ax, 44.0, 33, 16, 9, "变换与量化", fc="white", ec=S.DEEP_L, fs=8.2)
S.box(ax, 62.5, 33, 17, 9, "熵编码\n多符号 CDF", fc="white", ec=S.DEEP_L, fs=8.2)
S.box(ax, 82.0, 33, 15.5, 9, "码流", fc=S.GOLD_L, ec=S.GOLD, fs=8.6)

S.arrow(ax, (18.5, 37.5), (20.9, 37.5), color=S.DEEP)
S.arrow(ax, (41.5, 37.5), (43.9, 37.5), color=S.DEEP)
S.arrow(ax, (60.0, 37.5), (62.4, 37.5), color=S.DEEP)
S.arrow(ax, (79.5, 37.5), (81.9, 37.5), color=S.DEEP)
S.label(ax, 9.0, 44.6, "输入帧", fs=8.0, color=S.GRAY)

# 第二行：重建、环路与参考帧（自右向左流动）
S.box(ax, 53.0, 15, 17, 9, "重建\n反量化与反变换", fc="white", ec=S.DEEP_L, fs=8.2)
S.box(ax, 21.0, 15, 28, 9, "环路滤波\n去块 → CDEF → 环路恢复", fc="white", ec=S.TEAL, fs=8.0)
S.box(ax, 2.0, 15, 15, 9, "参考帧缓冲", fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)

S.arrow(ax, (51.5, 33), (61.5, 24.4), color=S.DEEP)
S.arrow(ax, (53.0, 19.5), (49.2, 19.5), color=S.DEEP)
S.arrow(ax, (21.0, 19.5), (17.3, 19.5), color=S.DEEP)

# 参考帧回到预测
S.arrow(ax, (9.5, 24.0), (30.0, 33.0), color=S.DEEP)
S.label(ax, 14.2, 27.8, "参考帧", fs=8.0, color=S.DEEP)

S.label(ax, 50.0, 7.0, "环路滤波后的重建图像存入参考帧缓冲，供后续帧的帧间预测使用", fs=8.2, color=S.GRAY)

S.save(fig, "pro", "ch17", "fig17-2.png")
