# -*- coding: utf-8 -*-
"""图 4-1 算术编码的区间细分：序列 ABC，概率 (0.5, 0.25, 0.25)。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import matplotlib.pyplot as plt

P = [("A", 0.5), ("B", 0.25), ("C", 0.25)]
SEQ = "ABC"


def split(low, w):
    """把区间 [low, low+w) 按 P 切成三段，返回每段的 (符号, 左端, 右端, 概率)。"""
    out = []
    acc = low
    for name, p in P:
        out.append((name, acc, acc + w * p, p))
        acc += w * p
    return out


def main():
    S.setup()
    fig, axes = plt.subplots(3, 1, figsize=(6.5, 4.3))
    fig.subplots_adjust(left=0.085, right=0.985, top=0.965, bottom=0.075, hspace=0.80)

    low, w = 0.0, 1.0
    for k, (ax, sym) in enumerate(zip(axes, SEQ)):
        segs = split(low, w)
        for name, a, b, p in segs:
            chosen = (name == sym)
            S.rect(ax, a, 0, b - a, 0.52, fc=S.DEEP if chosen else S.DEEP_XL,
                   ec=S.DEEP, lw=1.0, zorder=3)
            ax.text((a + b) / 2, 0.40, name, ha="center", va="center",
                    fontsize=11, color="white" if chosen else S.INK, zorder=5)
            ax.text((a + b) / 2, 0.14, "%.4f" % p, ha="center", va="center",
                    fontsize=8.8, color="white" if chosen else S.GRAY, zorder=5)
        ax.set_xlim(low, low + w)
        ax.set_ylim(-0.10, 1.02)
        ax.set_yticks([])
        ax.grid(False)
        for sp in ("left", "right", "top"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(axis="x", labelsize=9.5, colors=S.GRAY, length=2.5)
        ax.text(0.0, 1.13, "第 %d 步：当前区间 [%.6g, %.6g)，宽 %.6g" % (k + 1, low, low + w, w),
                transform=ax.transAxes, ha="left", va="bottom", fontsize=9.6, color=S.INK)
        for name, a, b, p in segs:
            if name == sym:
                low, w = a, b - a

    # 最后一步标出码点 0.34375 = 0.01011_2（最终区间的左端点）
    ax = axes[-1]
    ax.plot([0.34375, 0.34375], [0.0, 0.60], ls=":", lw=1.1, color=S.GOLD, zorder=6)
    ax.annotate("码点 0.34375 = 0.01011$_2$，5 bit", xy=(0.34375, 0.62),
                xytext=(0.3400, 0.92), fontsize=8.8, color=S.GOLD,
                ha="center", va="center",
                arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.9,
                                mutation_scale=8, shrinkA=2, shrinkB=1))
    S.save(fig, "pro", "ch04", "fig04-2.png")


main()
