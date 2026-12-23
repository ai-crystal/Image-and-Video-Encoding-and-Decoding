# -*- coding: utf-8 -*-
"""图 2-3 8 点 AR(1) 信源下变换编码增益随 rho 的变化（由式 (10)、(11) 计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

N = 8
n = np.arange(N)
k = np.arange(N)[:, None]
C = np.cos(np.pi * (2 * n + 1) * k / (2 * N))
C[0] *= np.sqrt(1 / N)
C[1:] *= np.sqrt(2 / N)

R = [np.ones(N) / np.sqrt(N)]
for m in range(1, N // 2):
    R.append(np.sqrt(2 / N) * np.cos(2 * np.pi * m * n / N))
    R.append(np.sqrt(2 / N) * np.sin(2 * np.pi * m * n / N))
R.append(np.ones(N) / np.sqrt(N) * (-1.0) ** n)
R = np.array(R)


def gain(var):
    var = np.asarray(var, float)
    return var.mean() / np.exp(np.log(var).mean())


rhos = np.linspace(0.05, 0.95, 181)
g_klt, g_dct, g_dft = [], [], []
for rho in rhos:
    i, j = np.meshgrid(np.arange(N), np.arange(N), indexing="ij")
    S_ = rho ** np.abs(i - j)
    g_klt.append(gain(np.linalg.eigvalsh(S_)))
    g_dct.append(gain(np.diag(C @ S_ @ C.T)))
    g_dft.append(gain(np.diag(R @ S_ @ R.T)))

dB = lambda g: 10 * np.log10(np.array(g))

fig, ax = S.canvas(6.4, 3.6)
ax.plot(rhos, dB(g_klt), color=S.DEEP, lw=2.8, label="KLT", zorder=3)
ax.plot(rhos, dB(g_dct), color=S.GOLD, lw=1.6, ls=(0, (4.5, 2.2)), label="DCT", zorder=5)
ax.plot(rhos, dB(g_dft), color=S.TEAL, lw=1.4, label="DFT（实形式）", zorder=2)
ax.axhline(0.0, color=S.GRAY, lw=1.1, ls=":", label="恒等基", zorder=1)

ax.set_xlim(0.03, 0.99)
ax.set_ylim(-0.4, 10.4)
ax.set_xlabel("相邻样本相关系数 $\\rho$")
ax.set_ylabel("变换编码增益 (dB)")
ax.legend(loc="upper left", frameon=False, fontsize=9.4, handlelength=2.0,
          labelspacing=0.3, bbox_to_anchor=(0.015, 0.985))
S.save(fig, "pro", "ch02", "fig02-3.png")
