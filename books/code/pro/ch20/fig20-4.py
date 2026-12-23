# -*- coding: utf-8 -*-
"""图 20-4  神经音频编码器框图：编码器、残差矢量量化多级码本、解码器，判别器只在训练时接入（示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.8)

# 主通路：波形 -> 编码器 -> 隐向量
S.box(ax, 2, 36, 8, 9, "$x$", fc=S.BG, ec=S.GRAY, fs=8.2)
S.box(ax, 13, 36, 16, 9, "编码器\n卷积下采样", fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)
S.box(ax, 32, 36, 7, 9, "$z$", fc=S.BG, ec=S.GRAY, fs=8.2)
S.arrow(ax, (10.3, 40.5), (12.7, 40.5), color=S.DEEP, lw=1.0, mutation=8)
S.arrow(ax, (29.3, 40.5), (31.7, 40.5), color=S.DEEP, lw=1.0, mutation=8)

# RVQ 区域
S.rect(ax, 41, 12, 29, 37, fc=S.DEEP_BG, ec=S.DEEP_L, lw=0.8, ls=(0, (3, 2)))
S.label(ax, 42.3, 46.6, "残差矢量量化（RVQ）", fs=7.8, ha="left", weight="bold")

S.box(ax, 44, 38.0, 10.5, 6.2, "码本 $C_1$", fc=S.WHITE, ec=S.DEEP, fs=8.0)
S.box(ax, 44, 28.0, 10.5, 6.2, "码本 $C_2$", fc=S.WHITE, ec=S.DEEP, fs=8.0)
S.box(ax, 44, 13.0, 10.5, 6.2, "码本 $C_{N_q}$", fc=S.WHITE, ec=S.DEEP, fs=8.0)

S.arrow(ax, (39.3, 41.1), (43.7, 41.1), color=S.DEEP, lw=1.0, mutation=8)

# 残差逐级下传
S.arrow(ax, (50.2, 37.7), (50.2, 34.3), color=S.DEEP, lw=1.0, mutation=8)
S.label(ax, 51.5, 36.2, "$r_1$", fs=8.0, ha="left")
S.arrow(ax, (50.2, 27.7), (50.2, 25.4), color=S.DEEP, lw=1.0, mutation=8)
S.label(ax, 51.5, 26.2, "$r_2$", fs=8.0, ha="left")
S.label(ax, 50.2, 23.6, "$\\vdots$", fs=8.0)
S.arrow(ax, (50.2, 22.2), (50.2, 19.5), color=S.DEEP, lw=1.0, mutation=8)

# 各级索引汇总
S.box(ax, 57.2, 14, 11.3, 30, "各级索引\n$i_1,\\ldots,i_{N_q}$\n每级\n$\\log_2 K$ bit",
      fc=S.GOLD_L, ec=S.GOLD, fs=8.0)
for y in (41.1, 31.1, 16.1):
    S.arrow(ax, (54.3, y), (57.0, y), color=S.DEEP, lw=1.0, mutation=8)

# 码流与解码
S.box(ax, 72.5, 32, 23, 9, "码流\n$N_q \\log_2 K$ bit/帧", fc=S.DEEP_L, ec=S.DEEP,
      tc=S.WHITE, fs=8.2)
S.box(ax, 72.5, 18, 16, 9.8, "解码器\n转置卷积", fc=S.DEEP_BG, ec=S.DEEP, fs=8.2)
S.box(ax, 74, 2, 12, 9, "$\\hat{x}$", fc=S.BG, ec=S.GRAY, fs=8.2)
S.arrow(ax, (68.8, 36.5), (72.2, 36.5), color=S.DEEP, lw=1.0, mutation=8)
S.arrow(ax, (84, 31.7), (84, 28.2), color=S.DEEP, lw=1.0, mutation=8)
S.arrow(ax, (80.5, 17.7), (80.5, 11.4), color=S.DEEP, lw=1.0, mutation=8)

# 训练时的判别器与损失（虚线）
S.box(ax, 25, 2, 20, 8.5, "多尺度 STFT 判别器\n（仅训练时接入）", fc=S.PLUM_L, ec=S.PLUM, fs=7.8,
      ls=(0, (3, 2)))
S.box(ax, 49, 2, 19, 9.5, "重建损失 +\n对抗损失", fc=S.RED_L, ec=S.RED, fs=8.0,
      ls=(0, (3, 2)))
S.arrow(ax, (6, 35.7), (6, 6.9), color=S.GRAY, lw=0.8, ls="--", mutation=8)
S.arrow(ax, (6.4, 6.75), (24.7, 6.75), color=S.GRAY, lw=0.8, ls="--", mutation=8)
S.arrow(ax, (73.7, 6.75), (68.3, 6.75), color=S.GRAY, lw=0.8, ls="--", mutation=8)
S.arrow(ax, (45.3, 6.75), (48.7, 6.75), color=S.GRAY, lw=0.8, ls="--", mutation=8)

S.save(fig, "pro", "ch20", "fig20-4.png")
