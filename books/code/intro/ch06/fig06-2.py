# -*- coding: utf-8 -*-
"""图 6-2　一个平滑的 8x8 块及其 DCT 系数。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

N = 8


def dct_mat(n):
    C = np.zeros((n, n))
    for k in range(n):
        for i in range(n):
            ck = np.sqrt(1.0 / n) if k == 0 else np.sqrt(2.0 / n)
            C[k, i] = ck * np.cos(np.pi * (2 * i + 1) * k / (2 * n))
    return C


C = dct_mat(N)
x = np.arange(N)
xx, yy = np.meshgrid(x, x)
blk = 120 + 6.0 * xx + 4.0 * yy + 18 * np.exp(-((xx - 5) ** 2 + (yy - 2) ** 2) / 5.0)
blk = np.round(blk)
Y = C @ (blk - 128.0) @ C.T
signed_log = np.sign(Y) * np.log10(1 + np.abs(Y))
print("DC = %.2f" % Y[0, 0])
print("DC 能量占比 %.3f" % (Y[0, 0] ** 2 / (Y ** 2).sum()))
print("|Y|>10 的系数个数", int((np.abs(Y) > 10).sum()), " |Y|>1 的个数", int((np.abs(Y) > 1).sum()))

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.3))
fig.subplots_adjust(left=0.03, right=0.97, top=0.97, bottom=0.14, wspace=0.22)

ax = axes[0]
im0 = ax.imshow(blk, cmap="gray", vmin=40, vmax=200, interpolation="nearest")
for i in range(N):
    for j in range(N):
        ax.text(j, i, "%d" % blk[i, j], ha="center", va="center", fontsize=8.0,
                color="white" if blk[i, j] < 120 else S.INK)
ax.set_xticks(range(N))
ax.set_yticks(range(N))
ax.tick_params(length=0)
ax.grid(False)
ax.text(0.5, -0.145, "（a）像素值", transform=ax.transAxes, ha="center", va="top", fontsize=9.6)

ax = axes[1]
im1 = ax.imshow(signed_log, cmap="RdBu_r", vmin=-2.6, vmax=2.6, interpolation="nearest")
ax.set_xticks(range(N))
ax.set_yticks(range(N))
ax.tick_params(length=0)
ax.grid(False)
ax.text(0.5, -0.145, "（b）DCT 系数", transform=ax.transAxes, ha="center", va="top", fontsize=9.6)
cb = fig.colorbar(im1, ax=ax, fraction=0.046, pad=0.03)
cb.set_label(r"$\mathrm{sign}(Y)\cdot\log_{10}(1+|Y|)$", fontsize=9.5)
cb.ax.tick_params(labelsize=9)

S.save(fig, "intro", "ch06", "fig06-2.png")
