# -*- coding: utf-8 -*-
"""图 9-1　DPCM 的编码器与解码器（闭环）。

编码器先做差、再量化，然后用反量化值重建本地图像并送回预测器；
解码器只做后一半，两边因此保持同样的预测值。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse  # noqa: E402

FIG_W, FIG_H = 6.8, 4.2
XLIM, YLIM = 100.0, 72.0
R = 2.4
KY = (YLIM / FIG_H) / (XLIM / FIG_W)


def main() -> None:
    fig, ax = S.diagram(FIG_W, FIG_H, xlim=(0, XLIM), ylim=(0, YLIM))

    def node(x, y, sign="+"):
        ax.add_patch(Ellipse((x, y), 2 * R, 2 * R * KY, facecolor="white",
                             edgecolor=S.DEEP, linewidth=0.9, zorder=5))
        S.label(ax, x, y, sign, fs=9.0, color=S.DEEP, weight="bold", zorder=6)

    # ---------------- 编码器 ----------------
    S.label(ax, 2, 68.6, "编码器", fs=9.0, ha="left", weight="bold", color=S.DEEP)
    S.label(ax, 2, 60.5, "输入 $x_n$", fs=8.4, ha="left")
    S.arrow(ax, (11.5, 60.5), (16.6, 60.5))
    node(19, 60.5)
    S.arrow(ax, (21.4, 60.5), (26, 60.5))
    S.box(ax, 26, 57, 15, 7, "量化 Q", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.2)
    S.arrow(ax, (41, 60.5), (48, 60.5))
    S.box(ax, 48, 57, 15, 7, "熵编码", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.2)
    S.arrow(ax, (63, 60.5), (68.5, 60.5))
    S.label(ax, 69.5, 60.5, "码流", fs=8.4, ha="left")

    S.box(ax, 26, 44, 15, 7, "反量化", fc=S.BG, ec=S.DEEP_L, fs=8.2)
    S.arrow(ax, (33.5, 57), (33.5, 51))
    S.label(ax, 35.4, 54, "量化索引", fs=8.0, ha="left", color=S.GRAY)

    S.arrow(ax, (41, 47.5), (44.6, 47.5))
    node(47, 47.5)
    S.arrow(ax, (47, 45.1), (47, 41))
    S.label(ax, 48.4, 43.2, "$\\hat{x}_n$", fs=9.0, ha="left")
    S.box(ax, 40, 34, 14, 7, "预测器 P", fc=S.GREEN_L, ec=S.GREEN, fs=8.2)
    S.arrow(ax, (40, 37.5), (19, 37.5), style="-")
    S.arrow(ax, (19, 37.5), (19, 58.1))
    S.label(ax, 17.4, 56.2, "$-$", fs=9.0, ha="right")

    # 分隔线
    S.line(ax, (2, 30.5), (98, 30.5), color=S.LGRAY, lw=0.8, ls="--")

    # ---------------- 解码器 ----------------
    S.label(ax, 2, 27.4, "解码器", fs=9.0, ha="left", weight="bold", color=S.DEEP)
    S.label(ax, 2, 19, "码流", fs=8.4, ha="left")
    S.arrow(ax, (12, 19), (18, 19))
    S.box(ax, 18, 15.5, 15, 7, "熵解码", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.2)
    S.arrow(ax, (33, 19), (39, 19))
    S.box(ax, 39, 15.5, 15, 7, "反量化", fc=S.BG, ec=S.DEEP_L, fs=8.2)
    S.arrow(ax, (54, 19), (59.6, 19))
    node(62, 19)
    S.arrow(ax, (64.4, 19), (72, 19))
    S.label(ax, 73, 19, "重建 $\\hat{x}_n$", fs=8.4, ha="left")

    S.box(ax, 24, 5, 14, 7, "预测器 P", fc=S.GREEN_L, ec=S.GREEN, fs=8.2)
    S.arrow(ax, (66, 19), (66, 8.5), style="-")
    S.arrow(ax, (66, 8.5), (38.2, 8.5))
    S.arrow(ax, (31, 12), (31, 13.4), style="-")
    S.arrow(ax, (31, 13.4), (62, 13.4), style="-")
    S.arrow(ax, (62, 13.4), (62, 16.6))

    S.save(fig, "intro", "ch09", "fig09-1.png")


if __name__ == "__main__":
    main()
