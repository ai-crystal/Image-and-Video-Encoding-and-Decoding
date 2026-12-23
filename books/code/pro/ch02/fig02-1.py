# -*- coding: utf-8 -*-
"""图 2-1 AR(1) 信源 rho=0.9 时 8 点 KLT 与 DCT 基向量的逐对比较（numpy 特征分解）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

N, rho = 8, 0.9
i, j = np.meshgrid(np.arange(N), np.arange(N), indexing="ij")
Sigma = rho ** np.abs(i - j)
w, U = np.linalg.eigh(Sigma)
U = U[:, ::-1]                      # 特征值从大到小

n = np.arange(N)
k = np.arange(N)[:, None]
C = np.cos(np.pi * (2 * n + 1) * k / (2 * N))
C[0] *= np.sqrt(1 / N)
C[1:] *= np.sqrt(2 / N)

# 特征向量的符号任意，取与 DCT 对应行内积为正的方向
for m in range(N):
    if U[:, m] @ C[m] < 0:
        U[:, m] = -U[:, m]

fig, axes = plt.subplots(2, 4, figsize=(6.9, 3.9), sharex=True, sharey=True)
for m, ax in enumerate(axes.flat):
    ax.bar(n, U[:, m], width=0.72, color=S.DEEP, alpha=0.78, edgecolor=S.DEEP,
           lw=0.5, label="KLT 基向量", zorder=2)
    ax.plot(n, C[m], color=S.GOLD, marker="o", ms=3.4, lw=1.5, label="DCT 基向量",
            zorder=4)
    ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
    ax.set_title("k = %d" % m, fontsize=9.4, pad=3)
    ax.set_ylim(-0.62, 0.62)
    ax.set_xticks(n)
    ax.tick_params(labelsize=8, length=2.5, pad=2)
    ax.grid(False, axis="x")
    ax.grid(True, axis="y", color=S.LGRAY, lw=0.45)
    if m % 4 == 0:
        ax.set_ylabel("分量值", fontsize=8.8)
    if m >= 4:
        ax.set_xlabel("样本序号 n", fontsize=8.8)

h, lab = axes.flat[0].get_legend_handles_labels()
fig.legend(h, lab, loc="upper center", ncol=2, frameon=False, fontsize=9.6,
           bbox_to_anchor=(0.5, 1.03), handlelength=1.6, columnspacing=2.2)
fig.tight_layout(rect=(0, 0, 1, 0.955), h_pad=0.9, w_pad=0.6)
S.save(fig, "pro", "ch02", "fig02-1.png")
