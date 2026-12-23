# -*- coding: utf-8 -*-
"""图 2-2　相邻两帧与帧差：合成场景（渐变背景 + 向右平移 4 像素的 40×40 方块）。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

H = W = 128


def scene(shift: int) -> np.ndarray:
    yy, xx = np.mgrid[0:H, 0:W]
    img = 40.0 + 0.6 * xx + 0.3 * yy
    img[44:84, 30 + shift:70 + shift] = 200.0
    return np.clip(img, 0, 255)


a = scene(0)
b = scene(4)
diff = np.abs(a - b)

S.setup()
fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.55))
fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.03, wspace=0.08)
for ax, img, title in [(axes[0], a, "(a) 第 $t$ 帧"), (axes[1], b, "(b) 第 $t+1$ 帧")]:
    ax.imshow(img, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(title, fontsize=9.6, pad=4)
    ax.grid(False)
im = axes[2].imshow(diff, cmap="magma", vmin=0, vmax=120, interpolation="nearest")
axes[2].set_xticks([])
axes[2].set_yticks([])
axes[2].set_title("(c) 差值绝对值", fontsize=9.6, pad=4)
axes[2].grid(False)
cb = fig.colorbar(im, ax=axes[2], fraction=0.046, pad=0.03)
cb.ax.tick_params(labelsize=8.4)
cb.outline.set_edgecolor(S.GRAY)
S.save(fig, "intro", "ch02", "fig02-2.png")

print("零差值像素比例 = %.4f" % (diff == 0).mean())
print("差值绝对值均值 = %.3f" % diff.mean())
print("两帧 PSNR = %.2f dB" % (10 * np.log10(255 ** 2 / ((a - b) ** 2).mean())))
