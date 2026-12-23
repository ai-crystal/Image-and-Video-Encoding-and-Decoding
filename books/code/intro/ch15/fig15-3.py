# -*- coding: utf-8 -*-
"""图 15-3　ABR 阶梯与档位选择（仿真模型）。

模型：切片时长 4 s，档位 480p 1.2 Mbit/s、720p 3.0 Mbit/s、1080p 6.0 Mbit/s；
每片的吞吐估计由给定的 12 个数值模拟；播放器按“不超过吞吐估计 0.85 倍的最高一档”选档。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

TIERS = [(1.2, "480p 1.2 Mbit/s"), (3.0, "720p 3.0 Mbit/s"), (6.0, "1080p 6.0 Mbit/s")]
THROUGHPUT = np.array([6.2, 7.4, 6.8, 5.0, 3.8, 2.6, 3.0, 4.4, 5.8, 7.2, 7.8, 6.6])
SAFETY = 0.85


def main() -> None:
    n = len(THROUGHPUT)
    seg = np.arange(1, n + 1)
    pick = []
    for tp in THROUGHPUT:
        best = TIERS[0][0]
        for rate, _ in TIERS:
            if rate <= SAFETY * tp:
                best = rate
        pick.append(best)
    pick = np.array(pick)

    fig, ax = S.canvas(6.6, 3.5)
    for rate, name in TIERS:
        ax.axhline(rate, color=S.GRAY, lw=0.8, ls="--", zorder=1)
        ax.text(n + 0.25, rate, name, fontsize=8.6, color=S.GRAY,
                va="center", ha="left",
                bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
    ax.plot(seg, THROUGHPUT, color=S.GOLD, lw=1.2, marker="o", ms=4.2,
            ls=":", zorder=2, label="吞吐估计")
    ax.step(np.append(seg, n + 1), np.append(pick, pick[-1]), where="post",
            color=S.DEEP, lw=1.7, zorder=3, label="选中的档位码率")
    ax.set_xlim(0.6, n + 3.4)
    ax.set_ylim(0, 8.8)
    ax.set_xlabel("切片序号（每片 4 秒）")
    ax.set_ylabel("码率 / (Mbit/s)")
    ax.set_xticks(seg)
    ax.legend(loc="upper left", frameon=False, ncol=2, fontsize=8.8,
              handlelength=1.8, columnspacing=1.4)
    S.save(fig, "intro", "ch15", "fig15-3.png")


if __name__ == "__main__":
    main()
