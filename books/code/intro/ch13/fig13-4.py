# -*- coding: utf-8 -*-
"""图 13-4　AAC 的 MDCT 窗：2048 点长窗与 8 个 256 点短窗（窗函数由公式计算）。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def main() -> None:
    S.setup()
    fig, axes = plt.subplots(2, 1, figsize=(6.6, 3.5), sharex=True)
    fig.subplots_adjust(left=0.085, right=0.975, top=0.93, bottom=0.155, hspace=0.55)

    # 长窗：2048 个样本的 sine 窗，窗内取 1024 个 MDCT 系数
    n = np.arange(2048)
    w_long = np.sin(np.pi / 2048 * (n + 0.5))
    ax = axes[0]
    ax.fill_between(n, 0, w_long, color=S.DEEP_BG, zorder=1)
    ax.plot(n, w_long, color=S.DEEP, lw=1.4, zorder=2)
    ax.set_ylim(0, 1.95)
    ax.set_xlim(0, 2048)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("窗系数", fontsize=9.5)
    ax.text(20, 1.80, "长窗：2048 个样本，输出 1024 个 MDCT 系数",
            fontsize=9.2, color=S.INK, va="center")
    ax.axvline(1024, color=S.GRAY, lw=0.6, ls=":")
    ax.text(1034, 0.10, "1024", fontsize=8.4, color=S.GRAY, ha="left", va="center")

    # 短窗：8 个 256 点 sine 窗，步进 128 个样本，整体居中于长窗内
    ax = axes[1]
    n_s = np.arange(256)
    w_short = np.sin(np.pi / 256 * (n_s + 0.5))
    for k in range(8):
        off = 448 + k * 128
        ax.fill_between(off + n_s, 0, w_short, color=S.GOLD_L, zorder=1, alpha=0.75)
        ax.plot(off + n_s, w_short, color=S.GOLD, lw=1.2, zorder=2)
    ax.set_ylim(0, 1.95)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("窗系数", fontsize=9.5)
    ax.set_xlabel("窗内的样本序号（48 kHz 采样时 2048 个样本约 42.7 ms）", fontsize=9.5)
    ax.text(20, 1.80, "短窗：8 个 256 点窗，步进 128 个样本，每个输出 128 个系数",
            fontsize=9.2, color=S.INK, va="center")
    ax.set_xticks([0, 448, 1024, 1600, 2048])
    ax.annotate("", xy=(1600, 1.30), xytext=(448, 1.30),
                arrowprops=dict(arrowstyle="<->", color=S.GRAY, lw=0.8))
    ax.text(1024, 1.37, "8 个短窗共 1152 个样本", fontsize=8.6, color=S.GRAY,
            ha="center", va="bottom")

    S.save(fig, "intro", "ch13", "fig13-4.png")


if __name__ == "__main__":
    main()
