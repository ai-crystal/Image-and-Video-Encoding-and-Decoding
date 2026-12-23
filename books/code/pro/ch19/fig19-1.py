# -*- coding: utf-8 -*-
"""图 19-1  可伸缩编码的分层结构：空间/质量层（左）与时间级（右）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.1)

# 左半：基本层 + 两个增强层，箭头表示层间预测
layers = [
    (36, "增强层 2\n分辨率再加倍，QP 更小", S.DEEP_BG, S.INK),
    (22, "增强层 1\n分辨率加倍，QP 更小", S.DEEP_BG, S.INK),
    (8, "基本层\n最低分辨率与质量", S.DEEP_L, S.WHITE),
]
for y, txt, fc, tc in layers:
    S.box(ax, 3, y, 40, 10, txt, fc=fc, ec=S.DEEP, tc=tc, fs=8.2)

S.arrow(ax, (12, 18), (12, 22), color=S.GOLD, lw=1.1)
S.arrow(ax, (12, 32), (12, 36), color=S.GOLD, lw=1.1)
S.label(ax, 14.5, 20, "层间预测", fs=8.0, color=S.GOLD, ha="left")
S.label(ax, 14.5, 34, "层间预测", fs=8.0, color=S.GOLD, ha="left")

# 右半：时间级与可解码的帧数
S.label(ax, 54, 46, "时间可伸缩：时间级决定帧率", fs=8.2, color=S.INK,
        ha="left", weight="bold")
rows = [
    (36.5, "时间级 0：仅关键帧（1/8 帧率）", 5.25, S.DEEP),
    (26.5, "时间级 0-1：再加 1 帧（1/4）", 10.5, S.DEEP_L),
    (16.5, "时间级 0-2：再加 2 帧（1/2）", 21.0, S.TEAL),
    (6.5, "全部时间级：8 帧（全帧率）", 42.0, S.GOLD_L),
]
for y, txt, w, c in rows:
    S.label(ax, 54, y, txt, fs=8.0, ha="left")
    S.rect(ax, 54, y - 6.2, w, 4.4, fc=c, ec=c, lw=0.5)

S.save(fig, "pro", "ch19", "fig19-1.png")
