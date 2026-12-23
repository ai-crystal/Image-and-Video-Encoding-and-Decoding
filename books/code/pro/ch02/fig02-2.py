# -*- coding: utf-8 -*-
"""图 2-2 AR(1) 信源 rho=0.9、N=8 时前 k 个系数的累计能量占比（由协方差矩阵计算）。"""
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

n = np.arange(N)
k = np.arange(N)[:, None]
C = np.cos(np.pi * (2 * n + 1) * k / (2 * N))
C[0] *= np.sqrt(1 / N)
C[1:] *= np.sqrt(2 / N)

# 实形式 DFT 基：常数、余弦/正弦成对、最高频余弦
R = [np.ones(N) / np.sqrt(N)]
for m in range(1, N // 2):
    R.append(np.sqrt(2 / N) * np.cos(2 * np.pi * m * n / N))
    R.append(np.sqrt(2 / N) * np.sin(2 * np.pi * m * n / N))
R.append(np.ones(N) / np.sqrt(N) * (-1.0) ** n)
R = np.array(R)

var_klt = np.sort(np.linalg.eigvalsh(Sigma))[::-1]
var_dct = np.sort(np.diag(C @ Sigma @ C.T))[::-1]
var_dft = np.sort(np.diag(R @ Sigma @ R.T))[::-1]
var_idn = np.diag(Sigma).copy()               # 恒等基：各分量方差都是 1

kk = np.arange(1, N + 1)
fig, ax = S.canvas(6.4, 3.5)
ax.plot(kk, np.cumsum(var_klt) / var_klt.sum(), color=S.DEEP, lw=2.6,
        marker="o", ms=4.2, label="KLT", zorder=4,
        markerfacecolor="white", markeredgewidth=1.4)
ax.plot(kk, np.cumsum(var_dct) / var_dct.sum(), color=S.GOLD, lw=1.5, ls=(0, (5, 2.4)),
        marker="s", ms=3.4, label="DCT", zorder=5)
ax.plot(kk, np.cumsum(var_dft) / var_dft.sum(), color=S.TEAL, lw=1.4, ls="-.",
        marker="^", ms=3.6, label="DFT（实形式）", zorder=3)
ax.plot(kk, np.cumsum(var_idn) / var_idn.sum(), color=S.GRAY, lw=1.3, ls=":",
        marker="d", ms=3.2, label="恒等基", zorder=2)

ax.axhline(0.9, color=S.LGRAY, lw=0.8, zorder=1)
ax.set_xlim(0.6, 8.4)
ax.set_ylim(0.08, 1.06)
ax.set_xticks(kk)
ax.set_xlabel("保留的系数个数 k")
ax.set_ylabel("累计能量占比")
ax.legend(loc="lower right", frameon=False, fontsize=9.4, handlelength=2.0,
          bbox_to_anchor=(0.99, 0.06), labelspacing=0.35)
S.save(fig, "pro", "ch02", "fig02-2.png")
