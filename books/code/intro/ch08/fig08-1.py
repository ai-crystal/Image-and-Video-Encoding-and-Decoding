# -*- coding: utf-8 -*-
"""图 8-1　五个符号的霍夫曼树。

概率取 0.40、0.25、0.15、0.12、0.08，自底向上合并得到码长 1、2、3、4、4，
平均码长 2.15 bit，熵 2.098 bit。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

PROB = [0.40, 0.25, 0.15, 0.12, 0.08]
NAMES = ["A", "B", "C", "D", "E"]
CODE = ["0", "10", "110", "1110", "1111"]

# 内部结点：概率之和
ROOT = (8.0, 25.0)
N60 = (26.0, 21.0)
N35 = (44.0, 16.5)
N20 = (62.0, 11.5)
LEAF_X = 80.0
LEAF_Y = [45.0, 35.0, 26.0, 16.0, 7.0]


def main() -> None:
    fig, ax = S.diagram(6.8, 3.5)

    def node(p, r, text):
        ax.add_patch(Circle(p, r, facecolor="white", edgecolor=S.DEEP,
                            linewidth=0.9, zorder=4))
        S.label(ax, p[0], p[1], text, fs=7.6, color=S.DEEP, weight="bold", zorder=6)

    def edge(p0, p1, bit):
        S.arrow(ax, p0, p1, color=S.DEEP_L, lw=0.9, style="-", shrinkA=0, shrinkB=0,
                zorder=1)
        # 0/1 标注放在靠近父结点处，沿边的法线方向偏移，避免压线
        t = 0.30
        x = p0[0] + t * (p1[0] - p0[0])
        y = p0[1] + t * (p1[1] - p0[1])
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        n = (dx * dx + dy * dy) ** 0.5
        x += -dy / n * 2.0
        y += dx / n * 2.0
        S.label(ax, x, y, bit, fs=7.4, color=S.GOLD, weight="bold", zorder=5)

    node(ROOT, 3.6, "1.00")
    node(N60, 3.4, "0.60")
    node(N35, 3.2, "0.35")
    node(N20, 3.0, "0.20")

    edge(ROOT, (LEAF_X, LEAF_Y[0]), "0")
    edge(ROOT, N60, "1")
    edge(N60, (LEAF_X, LEAF_Y[1]), "0")
    edge(N60, N35, "1")
    edge(N35, (LEAF_X, LEAF_Y[2]), "0")
    edge(N35, N20, "1")
    edge(N20, (LEAF_X, LEAF_Y[3]), "0")
    edge(N20, (LEAF_X, LEAF_Y[4]), "1")

    for i, (name, p, code) in enumerate(zip(NAMES, PROB, CODE)):
        S.box(ax, LEAF_X, LEAF_Y[i] - 3.5, 18.0, 7.0,
              "%s　p = %.2f\n码字 %s" % (name, p, code),
              fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
    S.save(fig, "intro", "ch08", "fig08-1.png")


if __name__ == "__main__":
    main()
