# -*- coding: utf-8 -*-
"""图 2-1　AR(1) 合成图像上，相邻像素相关系数随距离的衰减。

模型：行、列方向各做一次一阶自回归 x_{i,j} = rho*x_{i,j-1} + eps，
噪声 eps 为独立同分布的高斯白噪声，rho = 0.95，图像 512×512。
理论值：水平/垂直方向 rho^d，对角方向 rho^(2d)。
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

rho = 0.95
N = 512
rng = np.random.default_rng(7)
eps = rng.normal(0.0, 1.0, (N, N))
x = np.zeros((N, N))
x[:, 0] = eps[:, 0]
for j in range(1, N):
    x[:, j] = rho * x[:, j - 1] + eps[:, j]
y = np.zeros((N, N))
y[0, :] = x[0, :]
for i in range(1, N):
    y[i, :] = rho * y[i - 1, :] + x[i, :]
y = (y - y.mean()) / y.std()

ds = np.array([1, 2, 4, 8, 16, 32, 64])
ch, cv, cd = [], [], []
for d in ds:
    ch.append(np.corrcoef(y[:, :-d].ravel(), y[:, d:].ravel())[0, 1])
    cv.append(np.corrcoef(y[:-d, :].ravel(), y[d:, :].ravel())[0, 1])
    cd.append(np.corrcoef(y[:-d, :-d].ravel(), y[d:, d:].ravel())[0, 1])
ch, cv, cd = np.array(ch), np.array(cv), np.array(cd)

fig, ax = S.canvas(6.4, 3.3)
dd = np.logspace(0, np.log10(64), 200)
ax.plot(dd, rho ** dd, color=S.DEEP, lw=1.5, label=r"理论 $\rho^{d}$（水平/垂直）")
ax.plot(dd, rho ** (2 * dd), color=S.GOLD, lw=1.4, ls="--",
        label=r"理论 $\rho^{2d}$（对角）")
ax.plot(ds, ch, "o", ms=5.0, color=S.DEEP, label="合成图像：水平")
ax.plot(ds, cv, "s", ms=4.6, color=S.TEAL, mfc="none", mew=1.3,
        label="合成图像：垂直")
ax.plot(ds, cd, "^", ms=5.0, color=S.GOLD, mfc="none", mew=1.3,
        label="合成图像：对角")
ax.set_xscale("log")
ax.set_xticks(ds)
ax.set_xticklabels([str(v) for v in ds])
ax.set_xlim(0.9, 80)
ax.set_ylim(0, 1.02)
ax.set_xlabel("相隔距离 $d$（像素）")
ax.set_ylabel("相关系数")
ax.legend(loc="lower left", fontsize=8.6, frameon=False, ncol=1,
          handlelength=2.2, borderaxespad=0.3)
ax.text(0.97, 0.95, r"$\rho=0.95$", transform=ax.transAxes, ha="right",
        va="top", fontsize=9.6, color=S.INK)
fig.subplots_adjust(left=0.10, right=0.98, top=0.96, bottom=0.155)
S.save(fig, "intro", "ch02", "fig02-1.png")
for d, a, b, c in zip(ds, ch, cv, cd):
    print("d=%2d  H=%.3f V=%.3f D=%.3f  rho^d=%.3f rho^2d=%.3f"
          % (d, a, b, c, rho ** d, rho ** (2 * d)))
