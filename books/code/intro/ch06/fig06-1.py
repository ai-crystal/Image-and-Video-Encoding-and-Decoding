# -*- coding: utf-8 -*-
"""图 6-1　8x8 DCT 的 64 个基图像。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

N = 8


def dct_mat(n):
    C = np.zeros((n, n))
    for k in range(n):
        for i in range(n):
            ck = np.sqrt(1.0 / n) if k == 0 else np.sqrt(2.0 / n)
            C[k, i] = ck * np.cos(np.pi * (2 * i + 1) * k / (2 * n))
    return C


C = dct_mat(N)
gap = 1
big = np.full((N * (N + gap) - gap, N * (N + gap) - gap), np.nan)
for u in range(N):
    for v in range(N):
        blk = np.outer(C[u], C[v])
        r = u * (N + gap)
        c = v * (N + gap)
        big[r:r + N, c:c + N] = blk

S.setup()
fig, ax = plt.subplots(figsize=(5.4, 4.9))
fig.subplots_adjust(left=0.10, right=0.86, top=0.97, bottom=0.10)
cmap = plt.get_cmap("RdBu_r").copy()
cmap.set_bad("white")
im = ax.imshow(big, cmap=cmap, vmin=-0.25, vmax=0.25, interpolation="nearest")
centers = [u * (N + gap) + N / 2 - 0.5 for u in range(N)]
ax.set_xticks(centers)
ax.set_xticklabels([str(v) for v in range(N)])
ax.set_yticks(centers)
ax.set_yticklabels([str(u) for u in range(N)])
ax.set_xlabel("水平频率序号 $v$")
ax.set_ylabel("垂直频率序号 $u$")
ax.grid(False)
ax.tick_params(length=0)
# 块与块之间画细线，便于区分 64 个基图像
for k in range(N - 1):
    pos = k * (N + gap) + N - 0.5
    ax.axhline(pos, color=S.GRAY, lw=0.55)
    ax.axvline(pos, color=S.GRAY, lw=0.55)
cb = fig.colorbar(im, ax=ax, fraction=0.045, pad=0.03)
cb.set_label("基图像取值")
cb.ax.tick_params(labelsize=9)

S.save(fig, "intro", "ch06", "fig06-1.png")
