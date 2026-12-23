# -*- coding: utf-8 -*-
"""图 5-2　程序合成测试图在 4:2:0 下的重建与误差。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

H, W = 128, 128
img = np.full((H, W, 3), 0.93)

# 上半部分：四条饱和色块，块间留白
bars = [(0.90, 0.10, 0.10), (0.95, 0.82, 0.10), (0.10, 0.68, 0.20), (0.10, 0.20, 0.85)]
for i, c in enumerate(bars):
    img[10:58, 8 + 29 * i:8 + 29 * i + 25] = c

# 中间：两条细横条（1 像素宽的蓝条与 3 像素宽的红条）
img[64:65, 8:120] = (0.10, 0.20, 0.85)
img[68:71, 8:120] = (0.90, 0.10, 0.10)

# 下半部分：白底上的红色细斜线、品红小圆、黑白棋盘细条
for k in range(96):
    img[78 + k // 3, 8 + k] = (0.90, 0.10, 0.10)
yy, xx = np.mgrid[0:H, 0:W]
circ = (xx - 100) ** 2 + (yy - 104) ** 2 <= 12 ** 2
img[circ] = (0.85, 0.10, 0.75)
chk = ((xx // 2 + yy // 2) % 2 == 0)
reg = np.zeros((H, W), dtype=bool)
reg[96:120, 8:60] = True
img[reg & chk] = (0.08, 0.08, 0.08)
img[reg & ~chk] = (0.97, 0.97, 0.97)


def rgb2ycbcr(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    y = 0.299 * r + 0.587 * g + 0.114 * b
    cb = -0.168736 * r - 0.331264 * g + 0.5 * b
    cr = 0.5 * r - 0.418688 * g - 0.081312 * b
    return y, cb, cr


def ycbcr2rgb(y, cb, cr):
    r = y + 1.402 * cr
    g = y - 0.344136 * cb - 0.714136 * cr
    b = y + 1.772 * cb
    return np.clip(np.stack([r, g, b], axis=-1), 0.0, 1.0)


def down2(a):
    h, w = a.shape
    return a.reshape(h // 2, 2, w // 2, 2).mean(axis=(1, 3))


def up2(a):
    """双线性上采样：色度样本位于 2x2 亮度块中心。"""
    h, w = a.shape
    ys = (np.arange(2 * h) - 1) / 2.0
    xs = (np.arange(2 * w) - 1) / 2.0
    y0 = np.clip(np.floor(ys).astype(int), 0, h - 1)
    y1 = np.clip(y0 + 1, 0, h - 1)
    x0 = np.clip(np.floor(xs).astype(int), 0, w - 1)
    x1 = np.clip(x0 + 1, 0, w - 1)
    wy = (ys - np.floor(ys))[:, None]
    wx = (xs - np.floor(xs))[None, :]
    top = a[np.ix_(y0, x0)] * (1 - wx) + a[np.ix_(y0, x1)] * wx
    bot = a[np.ix_(y1, x0)] * (1 - wx) + a[np.ix_(y1, x1)] * wx
    return top * (1 - wy) + bot * wy


y, cb, cr = rgb2ycbcr(img)
rec = ycbcr2rgb(y, up2(down2(cb)), up2(down2(cr)))
err = np.abs(img - rec) * 4.0
print("4:2:0 重建平均绝对误差（8 bit 标度）: %.2f" % (np.abs(img - rec).mean() * 255))
print("误差最大值（8 bit 标度）: %.1f" % (np.abs(img - rec).max() * 255))

S.setup()
fig, axes = plt.subplots(1, 3, figsize=(6.7, 2.5))
fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.10, wspace=0.06)
titles = ["（a）原始测试图", "（b）4:2:0 重建", "（c）差值放大 4 倍"]
imgs = [img, rec, np.clip(err, 0, 1)]
for ax, t, im in zip(axes, titles, imgs):
    ax.imshow(im, interpolation="nearest")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_color(S.GRAY)
        sp.set_linewidth(0.6)
    ax.text(0.5, -0.045, t, transform=ax.transAxes, ha="center", va="top",
            fontsize=9.6, color=S.INK)

S.save(fig, "intro", "ch05", "fig05-2.png")
