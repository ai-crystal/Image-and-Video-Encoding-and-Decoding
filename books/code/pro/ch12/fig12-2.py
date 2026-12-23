# -*- coding: utf-8 -*-
"""图 12-2  仿射运动模型对规则网格的变形：平移、旋转缩放、剪切与六参数组合。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

# 4 参数：x' = a x - b y + tx, y' = b x + a y + ty；6 参数：再加两个剪切项
th = np.radians(20.0)
s = 1.15
cases = [
    ("(a) 平移  $(t_x,t_y)$", np.array([[1, 0, 1.6], [0, 1, -1.0], [0, 0, 1.0]])),
    ("(b) 旋转与缩放  $a=s\\cdot\\cos\\theta$\n$b=s\\cdot\\sin\\theta$", np.array([[s * np.cos(th), -s * np.sin(th), 0.0],
                                                                 [s * np.sin(th), s * np.cos(th), 0.0],
                                                                 [0, 0, 1.0]])),
    ("(c) 剪切  $x'=x+0.30y$", np.array([[1.0, 0.30, 0.0], [0.0, 1.0, 0.0], [0, 0, 1.0]])),
    ("(d) 六参数组合", np.array([[1.05, -0.22, 0.3], [0.12, 0.96, -0.4], [0, 0, 1.0]])),
]

S.setup()
fig, axes = plt.subplots(2, 2, figsize=(6.4, 4.4))
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.02, wspace=0.04, hspace=0.04)

g = np.arange(-2, 3)
X, Y = np.meshgrid(g, g, indexing="xy")

for ax, (name, M) in zip(axes.ravel(), cases):
    # 原始网格
    for k in g:
        ax.plot(X[k, :], Y[k, :], color=S.LGRAY, lw=0.7, ls="--", zorder=1)
        ax.plot(X[:, k], Y[:, k], color=S.LGRAY, lw=0.7, ls="--", zorder=1)
    # 变形后的网格
    Xp = M[0, 0] * X + M[0, 1] * Y + M[0, 2]
    Yp = M[1, 0] * X + M[1, 1] * Y + M[1, 2]
    for k in range(len(g)):
        ax.plot(Xp[k, :], Yp[k, :], color=S.DEEP, lw=1.0, zorder=2)
        ax.plot(Xp[:, k], Yp[:, k], color=S.DEEP, lw=1.0, zorder=2)
    ax.set_aspect("equal")
    ax.set_xlim(-4.8, 5.0)
    ax.set_ylim(-5.75, 3.9)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.text(0.1, -4.85, name, ha="center", va="center", fontsize=8.2, color=S.INK)

S.save(fig, "pro", "ch12", "fig12-2.png")
