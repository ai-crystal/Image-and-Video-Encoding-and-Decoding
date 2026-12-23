# -*- coding: utf-8 -*-
"""图 18-2　码率控制的反馈结构（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 3.0, ylim=(4, 50))

# 前馈通路
S.box(ax, 1.5, 36, 19, 8.5, "目标码率\n或 CRF 档位", fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)
S.box(ax, 25.0, 36, 21, 8.5, "比特分配\nGOP → 帧 → 块", fc="white", ec=S.DEEP_L, fs=8.2)
S.box(ax, 50.5, 36, 21, 8.5, "QP 决策\nR-Q 模型加校正", fc="white", ec=S.DEEP_L, fs=8.2)
S.box(ax, 76.0, 36, 21, 8.5, "编码器\nRDO 模式决策", fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)

S.arrow(ax, (20.5, 40.2), (24.9, 40.2), color=S.DEEP)
S.arrow(ax, (46.0, 40.2), (50.4, 40.2), color=S.DEEP)
S.arrow(ax, (71.5, 40.2), (75.9, 40.2), color=S.DEEP)

# 第二行：复杂度估计与实际比特
S.box(ax, 2.0, 14, 27, 8.5, "复杂度估计\nMAD、梯度、方差", fc="white", ec=S.GOLD, fs=8.2)
S.box(ax, 53.0, 14, 30, 8.5, "实际帧比特与缓冲区水位", fc="white", ec=S.TEAL, fs=8.2)

S.arrow(ax, (16.0, 22.6), (32.0, 35.9), color=S.GOLD)
S.arrow(ax, (86.0, 36.0), (72.0, 22.7), color=S.TEAL)
S.arrow(ax, (57.0, 22.6), (65.0, 35.9), color=S.TEAL)

S.label(ax, 13.0, 28.6, "前馈", fs=8.4, color=S.GOLD, ha="right")
S.label(ax, 56.5, 32.2, "反馈", fs=8.4, color=S.TEAL, ha="right")

S.label(ax, 50.0, 8.6, "前馈按复杂度调整比特分配，反馈按实际比特与缓冲区水位修正 QP", fs=8.2, color=S.GRAY)
S.label(ax, 50.0, 4.8, "反馈回路把长期码率拉回目标，前馈回路把比特分到复杂度高的帧与块", fs=8.2, color=S.GRAY)

S.save(fig, "pro", "ch18", "fig18-3.png")
