# -*- coding: utf-8 -*-
"""图 9-2　帧内预测的参考样本与方向。

左：当前 4×4 块、块上方的参考样本（A～D 在正上方，E～H 在右上方）与左侧的
    参考样本（I～L），虚线箭头表示把参考样本沿方向复制进块内。
右：预测方向的扇形示意，角度以块中心指向所用参考样本的方向标注。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

import numpy as np  # noqa: E402

FIG_W, FIG_H = 6.8, 3.3
XLIM, YLIM = 100.0, 40.0
KY = (YLIM / FIG_H) / (XLIM / FIG_W)
CELL = 4.5
X0, Y0 = 18.0, 10.0


def main() -> None:
    fig, ax = S.diagram(FIG_W, FIG_H, xlim=(0, XLIM), ylim=(0, YLIM))

    # 上方参考样本 A～H
    for k in range(8):
        x = X0 + k * CELL
        fc = S.GOLD_L if k < 4 else S.BG
        S.rect(ax, x, Y0 + 4 * CELL + 1.5, CELL, CELL, fc=fc, ec=S.GOLD, lw=0.7)
        S.label(ax, x + CELL / 2, Y0 + 4 * CELL + 1.5 + CELL / 2, "ABCDEFGH"[k],
                fs=8.0, color=S.INK)
    # 左侧参考样本 I～L
    for k in range(4):
        y = Y0 + (3 - k) * CELL
        S.rect(ax, X0 - CELL - 0.5, y, CELL, CELL, fc=S.GOLD_L, ec=S.GOLD, lw=0.7)
        S.label(ax, X0 - CELL / 2 - 0.5, y + CELL / 2, "IJKL"[k], fs=8.0, color=S.INK)

    # 当前 4×4 块
    S.rect(ax, X0, Y0, 4 * CELL, 4 * CELL, fc=S.DEEP_BG, ec=S.DEEP, lw=0.9)
    for k in range(1, 4):
        S.line(ax, (X0 + k * CELL, Y0), (X0 + k * CELL, Y0 + 4 * CELL), color=S.DEEP_L, lw=0.5)
        S.line(ax, (X0, Y0 + k * CELL), (X0 + 4 * CELL, Y0 + k * CELL), color=S.DEEP_L, lw=0.5)
    S.label(ax, X0 + 2 * CELL, Y0 - 3.2, "当前 4×4 块", fs=8.2, color=S.INK)
    S.label(ax, X0 + 2 * CELL, Y0 + 4 * CELL + 7.6, "参考样本", fs=8.2, color=S.GOLD)

    # 复制方向
    S.arrow(ax, (X0 + 2 * CELL, Y0 + 4 * CELL + 0.8), (X0 + 2 * CELL, Y0 + 2.2 * CELL),
            color=S.DEEP, lw=1.1, ls="--")
    S.arrow(ax, (X0 - 0.2, Y0 + 2 * CELL), (X0 + 2.2 * CELL, Y0 + 2 * CELL),
            color=S.DEEP, lw=1.1, ls="--")

    # 右侧：方向扇形
    cx, cy, r = 77.0, 18.0, 14.5

    def tip(ang):
        a = np.deg2rad(ang)
        return (cx + r * np.cos(a), cy + r * KY * np.sin(a))

    for ang in [45, 63.4, 90, 116.6, 135, 153.4, 180]:
        S.arrow(ax, (cx, cy), tip(ang), color=S.DEEP_L, lw=1.0)
    ax.plot([cx], [cy], marker="o", ms=3.5, color=S.DEEP, zorder=6)
    S.label(ax, cx, cy - 3.6, "当前块", fs=8.0, color=S.DEEP)
    S.label(ax, cx, tip(90)[1] + 2.2, "90° 垂直", fs=8.0, color=S.INK)
    S.label(ax, cx - r - 2.0, cy, "180° 水平", fs=8.0, color=S.INK, ha="right")
    S.label(ax, tip(45)[0] + 1.6, tip(45)[1] + 1.2, "45°", fs=8.0, color=S.INK, ha="left")
    S.label(ax, tip(135)[0] - 1.6, tip(135)[1] + 1.2, "135°", fs=8.0, color=S.INK, ha="right")

    S.save(fig, "intro", "ch09", "fig09-2.png")


if __name__ == "__main__":
    main()
