# -*- coding: utf-8 -*-
"""图 8-2　zigzag 扫描与游程编码。

左：8×8 块的 zigzag 扫描顺序（格内数字是扫描序号），程序生成的线性渐变块
    120 + 10i + 6j 经 8×8 DCT、按步长 16 均匀量化后，非零系数所在的位置涂色。
右：按 zigzag 顺序读出的交流系数（DC 单独编码，未画），尾部是一长串零。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402


def zigzag_order(n=8):
    order = []
    for s in range(2 * n - 1):
        if s % 2 == 0:
            rng = range(max(0, s - n + 1), min(n - 1, s) + 1)
        else:
            rng = range(min(n - 1, s), max(0, s - n + 1) - 1, -1)
        for i in rng:
            order.append((i, s - i))
    return order


def dct2(x):
    n = 8
    k = np.arange(n)
    c = np.cos(np.pi * (2 * k[None, :] + 1) * k[:, None] / (2 * n))
    c[0] *= np.sqrt(1.0 / n)
    c[1:] *= np.sqrt(2.0 / n)
    return c @ x @ c.T


def main() -> None:
    S.setup()
    zz = zigzag_order(8)
    idx = np.zeros((8, 8), dtype=int)
    for k, (i, j) in enumerate(zz):
        idx[i, j] = k

    ii, jj = np.mgrid[0:8, 0:8]
    block = 120.0 + 10.0 * ii + 6.0 * jj
    step = 16.0
    q = np.round(dct2(block) / step) * step
    seq = np.array([q[a, b] for a, b in zz])
    nz = np.nonzero(seq)[0]
    print("zigzag seq[:12]:", seq[:12].astype(int).tolist())
    print("nonzero positions:", nz.tolist())

    fig = plt.figure(figsize=(6.8, 3.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.45], wspace=0.28,
                          left=0.075, right=0.985, top=0.93, bottom=0.13)

    # 左：扫描顺序
    ax1 = fig.add_subplot(gs[0, 0])
    mask = np.zeros((8, 8))
    for a, b in zz:
        mask[a, b] = 1.0 if idx[a, b] in set(nz.tolist()) else 0.0
    ax1.imshow(mask, cmap=ListedColormap(["white", S.GOLD_L]), vmin=-0.5,
               vmax=1.5, interpolation="nearest")
    ax1.set_xticks(range(8))
    ax1.set_yticks(range(8))
    ax1.set_xticklabels(range(8), fontsize=8)
    ax1.set_yticklabels(range(8), fontsize=8)
    ax1.grid(False)
    for s in ax1.spines.values():
        s.set_visible(True)
        s.set_color(S.GRAY)
        s.set_linewidth(0.6)
    ax1.set_xticks(np.arange(-0.5, 8, 1), minor=True)
    ax1.set_yticks(np.arange(-0.5, 8, 1), minor=True)
    ax1.grid(which="minor", color=S.LGRAY, linewidth=0.6)
    ax1.tick_params(which="minor", length=0)
    ax1.tick_params(length=2)
    xs = [c for _, c in zz]
    ys = [r for r, _ in zz]
    ax1.plot(xs, ys, color=S.GOLD, lw=0.7, alpha=0.8, zorder=3)
    for a in range(8):
        for b in range(8):
            ax1.text(b, a, str(idx[a, b]), ha="center", va="center", fontsize=8,
                     color=S.INK, zorder=5)
    ax1.set_xlabel("列 $j$", fontsize=9.5)
    ax1.set_ylabel("行 $i$", fontsize=9.5)

    # 右：交流系数序列
    ax2 = fig.add_subplot(gs[0, 1])
    x = np.arange(1, 21)
    y = seq[1:21]
    ax2.axhline(0, color=S.GRAY, lw=0.7)
    ax2.vlines(x, 0, y, color=S.DEEP_L, lw=1.2)
    ax2.plot(x, y, linestyle="none", marker="o", ms=3.6, color=S.DEEP)
    ax2.set_xlim(0.2, 20.8)
    ax2.set_ylim(-215, 95)
    ax2.set_xticks([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 20])
    ax2.tick_params(labelsize=8)
    ax2.set_xlabel("zigzag 序号", fontsize=9.5)
    ax2.set_ylabel("量化系数（DC 除外）", fontsize=9.5)

    def bracket(x0, x1, y0, text):
        ax2.plot([x0, x0, x1, x1], [y0 - 6, y0, y0, y0 - 6], color=S.GOLD, lw=0.8)
        ax2.text((x0 + x1) / 2, y0 + 8, text, ha="center", va="bottom", fontsize=8,
                 color=S.GOLD)

    bracket(3, 5, 38, "3 个零")
    bracket(7, 8, 38, "2 个零")
    ax2.annotate("此后全是零，\n用 EOB 结束", xy=(11.6, 0), xytext=(13.2, -95),
                 fontsize=8, color=S.INK, ha="left",
                 arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8,
                                 shrinkA=1, shrinkB=2, mutation_scale=8))
    for xi, yi, lab in [(1, -176, "-176"), (2, -112, "-112"), (6, -16, "-16"),
                        (9, -16, "-16")]:
        ax2.text(xi + 0.35, yi - 14, lab, fontsize=8, color=S.DEEP, ha="left",
                 va="top")

    S.save(fig, "intro", "ch08", "fig08-2.png")


if __name__ == "__main__":
    main()
