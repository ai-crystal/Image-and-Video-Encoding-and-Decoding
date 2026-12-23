# -*- coding: utf-8 -*-
"""图 7-3　同一 8x8 块在两种量化步长下的重建与误差。"""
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
blk = np.array([
    [52, 55, 61, 66, 70, 61, 64, 73],
    [63, 59, 55, 90, 109, 85, 69, 72],
    [62, 59, 68, 113, 144, 104, 66, 73],
    [63, 58, 71, 122, 154, 106, 70, 69],
    [67, 61, 68, 104, 126, 88, 68, 70],
    [79, 65, 60, 70, 77, 68, 58, 75],
    [85, 71, 64, 59, 55, 61, 65, 83],
    [87, 79, 69, 68, 65, 76, 78, 94]], dtype=float)
Y = C @ (blk - 128.0) @ C.T

res = {}
for D in (8, 32):
    q = np.round(Y / D)
    rec = C.T @ (q * D) @ C + 128.0
    err = rec - blk
    mse = (err ** 2).mean()
    psnr = 10 * np.log10(255 ** 2 / mse)
    res[D] = (rec, err, int((q != 0).sum()), mse, psnr, np.abs(err).max())
    print("D=%2d 非零 %2d/64  MSE %7.2f  PSNR %5.2f dB  最大绝对误差 %5.1f"
          % (D, res[D][2], mse, psnr, res[D][5]))

S.setup()
fig, axes = plt.subplots(2, 3, figsize=(6.8, 5.1))
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.13, hspace=0.30, wspace=0.14)

# 第一行：原块与两种重建
top = [(blk, "（a）原块", 40, 200),
       (res[8][0], "（b）步长 8 重建\n36 个非零，41.1 dB", 40, 200),
       (res[32][0], "（c）步长 32 重建\n14 个非零，31.7 dB", 40, 200)]
for ax, (im, lab, vmin, vmax) in zip(axes[0], top):
    ax.imshow(im, cmap="gray", vmin=vmin, vmax=vmax, interpolation="nearest")
    for i in range(N):
        for j in range(N):
            ax.text(j, i, "%d" % round(im[i, j]), ha="center", va="center", fontsize=8.0,
                    color="white" if im[i, j] < 120 else S.INK)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xlabel(lab, fontsize=9.4)

# 第二行：误差，共用色标
err8 = res[8][1]
err32 = res[32][1]
im = axes[1][1].imshow(err8, cmap="RdBu_r", vmin=-25, vmax=25, interpolation="nearest")
axes[1][2].imshow(err32, cmap="RdBu_r", vmin=-25, vmax=25, interpolation="nearest")
axes[1][0].axis("off")

cax = axes[1][0].inset_axes([0.06, 0.40, 0.86, 0.09])
cb = fig.colorbar(im, cax=cax, orientation="horizontal")
cb.set_ticks([-24, -12, 0, 12, 24])
cb.ax.tick_params(labelsize=8.6)
axes[1][0].text(0.5, 0.55, "重建误差色标\n（亮度级，单位同像素值）", transform=axes[1][0].transAxes,
                ha="center", va="bottom", fontsize=9.0, color=S.INK)

for ax, (e, lab) in zip((axes[1][1], axes[1][2]),
                        ((err8, "（d）步长 8 的误差"), (err32, "（e）步长 32 的误差"))):
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xlabel(lab, fontsize=9.4)

S.save(fig, "intro", "ch07", "fig07-3.png")
