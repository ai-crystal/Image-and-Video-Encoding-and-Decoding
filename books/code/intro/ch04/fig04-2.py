# -*- coding: utf-8 -*-
"""图 4-2　一个 8×8 块：原块、按步长 32 量化后的重建块，以及 SSIM 的三个分量。

SSIM 定义（Wang 等，2004）：SSIM = l·c·s，
l = (2μxμy + C1)/(μx² + μy² + C1)，c = (2σxσy + C2)/(σx² + σy² + C2)，
s = (σxy + C2/2)/(σxσy + C2/2)，C1 = (0.01·255)²，C2 = (0.03·255)²。
这里把整个 8×8 块当作一个窗口计算。
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

x = np.array([[80, 84, 90, 98, 104, 108, 110, 108],
              [82, 86, 92, 100, 106, 110, 112, 110],
              [86, 90, 96, 104, 110, 114, 116, 114],
              [92, 96, 102, 110, 116, 120, 122, 120],
              [100, 104, 110, 118, 124, 128, 130, 128],
              [108, 112, 118, 126, 132, 136, 138, 136],
              [114, 118, 124, 132, 138, 142, 144, 142],
              [116, 120, 126, 134, 140, 144, 146, 144]], dtype=float)
D = 32.0
y = np.round(x / D) * D

mse = ((x - y) ** 2).mean()
psnr = 10 * np.log10(255 ** 2 / mse)
mux, muy = x.mean(), y.mean()
vx, vy = x.var(), y.var()
sxy = ((x - mux) * (y - muy)).mean()
C1 = (0.01 * 255) ** 2
C2 = (0.03 * 255) ** 2
l = (2 * mux * muy + C1) / (mux ** 2 + muy ** 2 + C1)
c = (2 * vx * vy + C2) / (vx ** 2 + vy ** 2 + C2)
s = (sxy + C2 / 2) / (np.sqrt(vx) * np.sqrt(vy) + C2 / 2)
ssim = l * c * s

S.setup()
fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.6),
                         gridspec_kw={"width_ratios": [1, 1, 1.45]})
fig.subplots_adjust(left=0.03, right=0.98, top=0.90, bottom=0.12, wspace=0.28)
for ax, img, t in [(axes[0], x, "(a) 原块"), (axes[1], y, "(b) 步长 32 重建")]:
    ax.imshow(img, cmap="gray", vmin=70, vmax=150, interpolation="nearest")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    ax.set_title(t, fontsize=9.2, pad=4)
axes[1].text(0.45, 0.75, "PSNR %.1f dB" % psnr, ha="left", va="center",
             fontsize=8.4, color=S.INK,
             bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.2))

ax = axes[2]
names = ["亮度 $l$", "对比 $c$", "结构 $s$", "SSIM"]
vals = [l, c, s, ssim]
cols = [S.DEEP_L, S.TEAL, S.GOLD, S.DEEP]
bars = ax.bar(range(4), vals, width=0.62, color=cols)
ax.set_xticks(range(4))
ax.set_xticklabels(names, fontsize=8.4)
ax.set_ylim(0, 1.18)
ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_title("(c) SSIM 的三个分量与乘积", fontsize=9.2, pad=4)
ax.grid(axis="x", visible=False)
for i, v in enumerate(vals):
    ax.text(i, v + 0.03, "%.3f" % v, ha="center", va="bottom", fontsize=8.2,
            color=S.INK)
S.save(fig, "intro", "ch04", "fig04-2.png")
print("MSE=%.3f PSNR=%.2f l=%.5f c=%.4f s=%.4f ssim=%.4f" % (mse, psnr, l, c, s, ssim))
