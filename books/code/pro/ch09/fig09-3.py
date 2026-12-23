# -*- coding: utf-8 -*-
"""图 9-3  ALF 的两种菱形模板：抽头位置与按中心对称合并后的系数编号。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.6, 3.1, xlim=(0, 100), ylim=(0, 50))

cs = 4.4          # 格边长
cy = 28


def draw(cx, r):
    """画出 |dx|+|dy| <= r 的菱形模板，并标出中心对称合并后的系数编号。"""
    index = {}
    n = 0
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if abs(dx) + abs(dy) > r:
                continue
            if (dx, dy) in index:
                continue
            if dx == 0 and dy == 0:
                index[(0, 0)] = 0
            else:
                n += 1
                index[(dx, dy)] = n
                index[(-dx, -dy)] = n
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            x = cx + dx * cs - cs / 2
            y = cy - dy * cs - cs / 2
            if abs(dx) + abs(dy) > r:
                S.rect(ax, x, y, cs, cs, fc="white", ec=S.LGRAY, lw=0.6, zorder=1)
                continue
            v = index[(dx, dy)]
            S.rect(ax, x, y, cs, cs, fc=S.GOLD_L if v == 0 else S.DEEP_BG,
                   ec=S.DEEP_L if v == 0 else S.DEEP, lw=0.8, zorder=3)
            S.label(ax, cx + dx * cs, cy - dy * cs, str(v), fs=8.4, zorder=5,
                    color=S.GOLD if v == 0 else S.DEEP)
    return len(set(index.values()))


n5 = draw(26, 2)
n7 = draw(74, 3)

S.label(ax, 26, 8.0, "5×5 菱形：13 个抽头，7 个系数", fs=8.4, color=S.INK)
S.label(ax, 74, 8.0, "7×7 菱形：25 个抽头，13 个系数", fs=8.4, color=S.INK)
S.label(ax, 50, 2.2, "编号相同的两个位置共用一个系数，中心系数由归一化条件定出",
        fs=8.0, color=S.GRAY)

S.save(fig, "pro", "ch09", "fig09-3.png")
print("系数个数：", n5, n7)
