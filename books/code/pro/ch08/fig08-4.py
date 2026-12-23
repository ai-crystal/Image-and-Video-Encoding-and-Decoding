# -*- coding: utf-8 -*-
"""图 8-4 三种时频划分的示意：PQMF 的均匀子带、MDCT 的 50% 重叠、小波的倍频程分解。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

S.setup()
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.9))
fig.subplots_adjust(left=0.03, right=0.985, top=0.84, bottom=0.10, wspace=0.18)

NB = 8
for ax in axes:
    ax.set_xlim(0, 1.06)
    ax.set_ylim(0, 1.06)
    ax.axis("off")
    ax.grid(False)

# (a) PQMF：8 个均匀子带（示意），4 个相邻帧互不重叠
ax = axes[0]
for f in range(4):
    for b in range(NB):
        S.rect(ax, f * 0.25 + 0.004, b / NB + 0.004, 0.242, 1.0 / NB - 0.008,
               fc=S.DEEP_XL if (f + b) % 2 == 0 else S.DEEP_BG, ec=S.DEEP_L, lw=0.7)
ax.set_title("(a) PQMF：均匀子带", fontsize=9.4, color=S.INK, pad=6)

# (b) MDCT：8 个子带，帧长 0.30、步进 0.15，相邻帧重叠一半
ax = axes[1]
for f in range(5):
    for b in range(NB):
        S.rect(ax, f * 0.15 + 0.002, b / NB + 0.004, 0.296, 1.0 / NB - 0.008,
               fc=S.TEAL, ec=S.DEEP, lw=0.7, alpha=0.22)
ax.set_title("(b) MDCT：50% 重叠", fontsize=9.4, color=S.INK, pad=6)

# (c) 小波：倍频程分解，频率越低时间分辨率越粗
ax = axes[2]
for t in range(2):                                   # 最细层：频率上半，时间 2 段
    S.rect(ax, t * 0.5, 0.5, 0.5, 0.5, fc=S.RED_L, ec=S.RED, lw=0.7)
for t in range(4):                                   # 第二层
    S.rect(ax, t * 0.25, 0.25, 0.25, 0.25, fc=S.GOLD_L, ec=S.GOLD, lw=0.7)
for t in range(8):                                   # 第三层
    S.rect(ax, t * 0.125, 0.125, 0.125, 0.125, fc=S.GREEN_L, ec=S.GREEN, lw=0.7)
S.rect(ax, 0.0, 0.0, 1.0, 0.125, fc=S.DEEP_XL, ec=S.DEEP_L, lw=0.7)   # 最粗层：一个频带、整段时间
ax.set_title("(c) 小波：倍频程分解", fontsize=9.4, color=S.INK, pad=6)

for ax, tag in zip(axes, ["无重叠，帧间有边界", "帧移为帧长的一半", "低频：频带窄、时间段长"]):
    S.label(ax, 0.5, -0.075, tag, fs=7.6, color=S.GRAY)

S.save(fig, "pro", "ch08", "fig08-4.png")
