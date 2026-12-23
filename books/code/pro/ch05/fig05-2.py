# -*- coding: utf-8 -*-
"""图 5-2 块匹配的 SSD 误差曲面（合成平移场景，真实位移 (3, -2)）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

N, B, POS, W = 96, 16, 32, 7
rng = np.random.default_rng(7)


def textured():
    """宽带纹理：若干不同方向、不同频率的正弦叠加，再加少量噪声。"""
    y, x = np.mgrid[0:N, 0:N].astype(float)
    img = np.zeros((N, N))
    for fx, fy, ph, amp in [(0.09, 0.02, 0.3, 30), (0.03, 0.11, 1.1, 26),
                            (0.07, -0.06, 2.0, 22), (0.15, 0.12, 0.7, 16),
                            (0.02, 0.16, 2.7, 12)]:
        img += amp * np.sin(2 * np.pi * (fx * x + fy * y) + ph)
    return 128 + img + rng.normal(0, 3, (N, N))


def periodic():
    """周期纹理：只沿水平方向的单一正弦，周期为 8 像素。"""
    y, x = np.mgrid[0:N, 0:N].astype(float)
    return 128 + 45 * np.sin(2 * np.pi * x / 8.0)


def ssd_surface(base, dx0, dy0, noise=2.0):
    cur = np.zeros_like(base)
    cur[:N - 2, 3:] = base[2:, :N - 3]          # 内容平移 (+3, -2)
    cur = cur + rng.normal(0, noise, (N, N))
    blk = base[POS:POS + B, POS:POS + B]
    surf = np.zeros((2 * W + 1, 2 * W + 1))
    for dy in range(-W, W + 1):
        for dx in range(-W, W + 1):
            cand = cur[POS + dy:POS + dy + B, POS + dx:POS + dx + B]
            surf[dy + W, dx + W] = np.sum((blk - cand) ** 2)
    return surf


fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.3))
fig.subplots_adjust(left=0.07, right=0.97, top=0.90, bottom=0.16, wspace=0.42)
for ax, base, name in [(axes[0], textured(), "(a) 宽带纹理"),
                       (axes[1], periodic(), "(b) 周期纹理")]:
    surf = ssd_surface(base, 3, -2)
    im = ax.imshow(surf / surf.max(), origin="lower", extent=[-W - 0.5, W + 0.5, -W - 0.5, W + 0.5],
                   cmap="viridis", aspect="equal")
    ax.plot([3], [-2], marker="o", ms=8, mfc="none", mec=S.RED, mew=1.6)
    ax.set_xlabel("水平偏移 $\\Delta x$")
    ax.set_ylabel("垂直偏移 $\\Delta y$")
    ax.grid(False)
    ax.tick_params(labelsize=9.2)
    ax.text(0.0, 1.04, name, transform=ax.transAxes, fontsize=9.4, color=S.INK,
            ha="left", va="bottom")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    cb.ax.tick_params(labelsize=8.6)
    cb.outline.set_linewidth(0.5)
    cb.set_label("SSD / 最大值", fontsize=8.8)
S.save(fig, "pro", "ch05", "fig05-2.png")
