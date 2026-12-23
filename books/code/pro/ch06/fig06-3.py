# -*- coding: utf-8 -*-
"""图 6-3 块划分的率失真比较（示意模型，参数见图注与脚本）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

AREA = 256          # 一个 16x16 区域
H = 5.5             # 残差每像素的微分熵（模型假设）
DELTAS = np.array([4, 5.66, 8, 11.3, 16, 22.6, 32])


def model(N, header, eta):
    """返回 (R, D)：D = eta * AREA * Delta^2 / 12，R = AREA*(H - log2 Delta) + 块数*头部。"""
    nb = AREA // (N * N)
    R = AREA * (H - np.log2(DELTAS)) + nb * header
    D = eta * AREA * DELTAS ** 2 / 12.0
    return R, D


sets = [
    ("4×4（16 块）", model(4, 8, 0.35 + 0.012 * DELTAS), S.TEAL, "o"),
    ("8×8（4 块）", model(8, 10, 0.65 + 0.012 * DELTAS), S.GOLD, "s"),
    ("16×16（1 块）", model(16, 12, np.ones_like(DELTAS)), S.PLUM, "^"),
]


def lower_hull(R, D):
    pts = sorted(zip(R, D))
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            cross = (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)
            if cross <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return np.array(hull)


allR = np.concatenate([s[1][0] for s in sets])
allD = np.concatenate([s[1][1] for s in sets])
hull = lower_hull(allR, allD)

fig, ax = S.canvas(6.4, 3.6)
for name, (R, D), color, mk in sets:
    ax.plot(R, D, color=color, lw=1.1, ls="--", marker=mk, ms=5.5, mfc="white",
            mew=1.2, label=name, zorder=3)

# 下凸包（在 (R, D) 线性空间内计算，按段采样后画到对数纵轴上）
for i in range(len(hull) - 1):
    xs = np.linspace(hull[i, 0], hull[i + 1, 0], 40)
    ys = np.linspace(hull[i, 1], hull[i + 1, 1], 40)
    ax.plot(xs, ys, color=S.DEEP, lw=2.0, zorder=4,
            label="下凸包" if i == 0 else None)
ax.plot(hull[:, 0], hull[:, 1], "o", ms=5, color=S.DEEP, zorder=5)

ax.set_yscale("log")
ax.set_xlim(0, 1200)
ax.set_ylim(60, 60000)
ax.set_xlabel("码率 $R$（bit / 16×16 区域）")
ax.set_ylabel("失真 $D$（对数刻度）")
ax.legend(loc="lower left", frameon=False, fontsize=9.0, handlelength=2.0,
          bbox_to_anchor=(0.0, 0.02))
S.save(fig, "pro", "ch06", "fig06-3.png")
