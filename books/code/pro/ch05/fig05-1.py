# -*- coding: utf-8 -*-
"""图 5-1 光流约束方程的几何：I_x u + I_y v = -I_t 是一条直线。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

Ix, Iy, It = 0.5, -0.25, -0.1          # 一组便于作图的梯度与时间导数

fig, ax = S.canvas(6.4, 3.6)
u = np.linspace(-0.45, 0.85, 200)
v = (-It - Ix * u) / Iy
ax.plot(u, v, color=S.DEEP, lw=1.6, label="约束直线 $I_xu+I_yv=-I_t$", zorder=2)

un, vn = -It * Ix / (Ix ** 2 + Iy ** 2), -It * Iy / (Ix ** 2 + Iy ** 2)
ut, vt = 0.36, 0.32

# 沿直线的切向分量（两个解都在直线上，这一段就是切向自由度）
ax.plot([un, ut], [vn, vt], color=S.TEAL, lw=2.8, alpha=0.55, solid_capstyle="round",
        label="切向分量（沿直线）", zorder=3)

ax.annotate("", xy=(un, vn), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=1.4, mutation_scale=11),
            zorder=5)
ax.plot([un], [vn], "o", ms=5.5, color=S.RED, zorder=6)
ax.annotate("", xy=(ut, vt), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=S.TEAL, lw=1.3, mutation_scale=11),
            zorder=5)
ax.plot([ut], [vt], "o", ms=5.5, color=S.TEAL, zorder=6)

ax.text(0.20, -0.15, "法向流 $(0.16,\\,-0.08)$", color=S.RED, fontsize=9.4,
        ha="left", va="top")
ax.text(0.395, 0.30, "另一个解 $(0.36,\\,0.32)$", color=S.TEAL, fontsize=9.4,
        ha="left", va="center")

ax.axhline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.axvline(0, color=S.GRAY, lw=0.6, zorder=1)
ax.set_xlim(-0.45, 0.92)
ax.set_ylim(-0.55, 0.62)
ax.set_xlabel("水平位移 $u$")
ax.set_ylabel("垂直位移 $v$")
ax.legend(loc="upper left", frameon=False, fontsize=9.2, handlelength=1.6,
          bbox_to_anchor=(0.0, 1.0))
S.save(fig, "pro", "ch05", "fig05-1.png")
