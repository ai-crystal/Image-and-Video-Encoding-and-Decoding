# -*- coding: utf-8 -*-
"""图 16-4　MP3 比特池的仿真：固定帧预算下，富余比特存进池子，难帧从池子里取。"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def main() -> None:
    rng = np.random.default_rng(20261223)
    n = 60
    budget = 3344          # 128 kbit/s、44.1 kHz：每帧 418 字节
    cap = 511 * 8          # main_data_begin 为 9 位，比特池最多 511 字节

    need = 2900 + rng.integers(-350, 351, size=n)
    need[28] = 5750        # 两个难帧：瞬态与强音头
    need[29] = 5600

    used = np.zeros(n)
    level = np.zeros(n)
    pool = 0.0
    for t in range(n):
        avail = pool + budget
        used[t] = min(need[t], avail)
        pool = min(cap, avail - used[t])
        level[t] = pool

    print("平均每帧比特 %.0f，池子最高 %.0f 字节，第 29 帧水位 %.0f 字节"
          % (used.mean(), level.max() / 8, level[29] / 8))

    S.setup()
    fig, axes = plt.subplots(2, 1, figsize=(6.6, 3.6), sharex=True,
                             gridspec_kw={"height_ratios": [1.25, 1.0]})
    fig.subplots_adjust(left=0.095, right=0.975, top=0.95, bottom=0.16, hspace=0.42)

    ax = axes[0]
    ax.bar(np.arange(n), used, width=0.72, color=S.DEEP_L, edgecolor="none", zorder=2)
    ax.axhline(budget, color=S.GOLD, lw=1.2, ls="--", zorder=3)
    ax.text(58, budget + 130, "每帧预算 3344 bit", color=S.GOLD, fontsize=8.8,
            ha="right", va="bottom")
    ax.set_ylim(0, 6800)
    ax.set_ylabel("每帧比特数", fontsize=9.5)
    ax.annotate("难帧从池子里借", xy=(28.6, 5700), xytext=(36, 5900),
                fontsize=8.8, color=S.INK,
                arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8))

    ax = axes[1]
    ax.fill_between(np.arange(n), 0, level / 8, color=S.GOLD_L, zorder=1)
    ax.plot(np.arange(n), level / 8, color=S.GOLD, lw=1.3, zorder=2)
    ax.axhline(cap / 8, color=S.GRAY, lw=0.8, ls=":")
    ax.text(1, cap / 8 + 12, "上限 511 字节", fontsize=8.6, color=S.GRAY, va="bottom")
    ax.set_ylim(0, 600)
    ax.set_xlim(-0.8, n - 0.2)
    ax.set_ylabel("比特池水位（字节）", fontsize=9.5)
    ax.set_xlabel("帧序号（44.1 kHz 下每帧 1152 个样本，约 26.1 ms）", fontsize=9.5)
    ax.set_xticks([0, 10, 20, 30, 40, 50, 59])

    S.save(fig, "intro", "ch16", "fig16-4.png")


if __name__ == "__main__":
    main()
