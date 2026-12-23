# -*- coding: utf-8 -*-
"""图 6-4 音频频带的步长与噪声掩蔽比：均匀步长与按掩蔽阈值分配（示意模型，公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

# 示意模型：8 个等宽频带，各 100 个系数；信号方差与掩蔽阈值以 dB 给定
NB = 8
N = np.full(NB, 100.0)
sig_db = np.array([70.0, 68.0, 63.0, 58.0, 52.0, 46.0, 40.0, 34.0])
smr_db = np.array([8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0])
mask_db = sig_db - smr_db
sig2 = 10 ** (sig_db / 10)
mask = 10 ** (mask_db / 10)


def bits_of(D):
    """高码率公式 R_b = (N_b/2) log2(sigma_b^2 / D_b)，D 为各带失真组成的数组。"""
    return np.sum(N / 2 * np.log2(sig2 / D))


def solve(f, target, lo, hi):
    """二分求单调递减函数 f(x) = target 的根。"""
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        if f(mid) > target:
            lo = mid
        else:
            hi = mid
    return np.sqrt(lo * hi)


R0 = 3200.0                                  # 每系数 4 bit
D_uni = solve(lambda D: bits_of(np.full(NB, D)), R0, 1e-6, 1e6)
c = solve(lambda c: np.sum(N / 2 * np.log2(sig2 / (c * mask))), R0, 1e-12, 1e6)
D_opt = c * mask

step_uni = 10 * np.log10(12 * D_uni)         # 步长以 dB 表示
step_opt = 10 * np.log10(12 * D_opt)
nmr_uni = 10 * np.log10(D_uni / mask)
nmr_opt = 10 * np.log10(D_opt / mask)

fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.2))
fig.subplots_adjust(left=0.105, right=0.975, top=0.90, bottom=0.17, wspace=0.30)
x = np.arange(NB)
ticks = ["%d" % (i + 1) for i in range(NB)]

ax = axes[0]
adj = step_opt - step_uni
ax.axhline(0, color=S.GOLD, lw=1.1, ls="--", label="均匀步长（基准）")
ax.bar(x, adj, width=0.52, color=S.DEEP_XL, edgecolor=S.DEEP, lw=0.8,
       label="按掩蔽阈值分配")
ax.set_xticks(x)
ax.set_xticklabels(ticks, fontsize=9.2)
ax.set_xlabel("频带编号（由低到高）")
ax.set_ylabel("步长调整（dB）")
ax.set_title("(a) 各带步长", fontsize=9.6, color=S.INK, pad=4)
ax.legend(loc="lower left", frameon=False, fontsize=8.6, handlelength=1.6)
ax.set_ylim(-30, 26)

ax = axes[1]
ax.bar(x - 0.19, nmr_uni, width=0.36, color=S.GOLD_L, edgecolor=S.GOLD, lw=0.8, label="均匀步长")
ax.bar(x + 0.19, nmr_opt, width=0.36, color=S.DEEP_XL, edgecolor=S.DEEP, lw=0.8,
       label="按掩蔽阈值分配")
ax.axhline(0, color=S.RED, lw=1.0)
ax.set_xticks(x)
ax.set_xticklabels(ticks, fontsize=9.2)
ax.set_xlabel("频带编号（由低到高）")
ax.set_ylabel("噪声掩蔽比（dB）")
ax.set_title("(b) 各带噪声掩蔽比", fontsize=9.6, color=S.INK, pad=4)
ax.legend(loc="lower right", frameon=False, fontsize=8.6, handlelength=1.6)
ax.set_ylim(-42, 22)

S.save(fig, "pro", "ch06", "fig06-4.png")
print("D_uni %.1f dB, D_opt %s" % (10 * np.log10(D_uni), np.round(10 * np.log10(D_opt), 1)))
print("NMR uniform", np.round(nmr_uni, 1))
print("NMR optimal", np.round(nmr_opt, 1))
print("weighted distortion: uniform %.1f dB, optimal %.1f dB" % (
    10 * np.log10(np.sum(D_uni / mask)), 10 * np.log10(np.sum(D_opt / mask))))
print("bits check", bits_of(np.full(NB, D_uni)), bits_of(D_opt))
