# -*- coding: utf-8 -*-
"""图 10-3  按 CSF 倒数加权的 8×8 量化矩阵（Mannos–Sakrison 近似，DC 归一到 16）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

PPD = 48.0          # 假设每度视角 48 个像素
Q0 = 16.0           # DC 步长


def csf(f):
    return 2.6 * (0.0192 + 0.114 * f) * np.exp(-(0.114 * f) ** 1.1)


fs = np.linspace(0.01, 60.0, 6000)
f_peak = fs[int(np.argmax(csf(fs)))]

Q = np.zeros((8, 8))
for kx in range(8):
    for ky in range(8):
        f = np.hypot(kx, ky) * PPD / 16.0          # 该基函数的空间频率（周期/度）
        Q[kx, ky] = Q0 * csf(f_peak) / csf(max(f, f_peak))

S.setup()
fig, ax = plt.subplots(figsize=(5.6, 4.9))
fig.subplots_adjust(left=0.135, right=0.985, top=0.975, bottom=0.125)

im = ax.imshow(Q, cmap="YlOrBr", vmin=0, vmax=90)
ax.set_xticks(range(8))
ax.set_yticks(range(8))
ax.grid(False)
ax.set_xlabel("水平频率索引")
ax.set_ylabel("垂直频率索引")
for i in range(8):
    for j in range(8):
        v = int(round(Q[i, j]))
        ax.text(j, i, str(v), ha="center", va="center", fontsize=8.6,
                color="white" if v > 55 else S.INK)

cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
cb.set_label("量化步长（整数）", fontsize=10.5)
cb.ax.tick_params(labelsize=9)
cb.outline.set_linewidth(0.6)

S.save(fig, "pro", "ch10", "fig10-3.png")
print("峰值频率 %.2f 周期/度，矩阵范围 %d..%d" % (f_peak, round(Q.min()), round(Q.max())))
