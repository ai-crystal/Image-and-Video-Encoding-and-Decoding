# -*- coding: utf-8 -*-
"""图 10-2　块匹配的 SAD 误差曲面（仿真）。

参考帧由若干正弦分量叠加生成（96×96），当前帧由参考帧平移 (3, -2) 像素
得到并叠加标准差 3 的噪声。当前帧 (50, 50) 处的 8×8 块在 [-8, 8] 的搜索范围里
逐个候选位置计算 SAD，画出误差曲面以及过最小值的那一行。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

H = W = 96
SHIFT_X, SHIFT_Y = -3, 2
RANGE = 8
BS = 8


def texture(rng):
    y, x = np.mgrid[0:H, 0:W]
    t = np.zeros((H, W))
    for _ in range(6):
        fx, fy = rng.uniform(0.05, 0.35, 2)
        ph = rng.uniform(0, 2 * np.pi)
        amp = rng.uniform(15, 40)
        t += amp * np.sin(fx * x + fy * y + ph)
    return 128 + t + rng.normal(0, 4, (H, W))


def main() -> None:
    rng = np.random.default_rng(7)
    ref = np.clip(texture(rng), 0, 255)
    cur = np.roll(np.roll(ref, SHIFT_Y, axis=0), SHIFT_X, axis=1)
    cur = np.clip(cur + rng.normal(0, 3, (H, W)), 0, 255)

    y0, x0 = 50, 50
    blk = cur[y0:y0 + BS, x0:x0 + BS]
    sad = np.zeros((2 * RANGE + 1, 2 * RANGE + 1))
    for i, dy in enumerate(range(-RANGE, RANGE + 1)):
        for j, dx in enumerate(range(-RANGE, RANGE + 1)):
            cand = ref[y0 + dy:y0 + dy + BS, x0 + dx:x0 + dx + BS]
            sad[i, j] = np.abs(blk - cand).sum()
    iy, ix = np.unravel_index(np.argmin(sad), sad.shape)
    best_dx, best_dy = ix - RANGE, iy - RANGE
    print("best (dx, dy) = (%d, %d), SAD = %.0f" % (best_dx, best_dy, sad[iy, ix]))
    print("SAD at (0,0) = %.0f" % sad[RANGE, RANGE])
    print("SAD max = %.0f, min = %.0f" % (sad.max(), sad.min()))

    S.setup()
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.0),
                             gridspec_kw=dict(width_ratios=[1.25, 1.0]))
    fig.subplots_adjust(left=0.085, right=0.975, top=0.95, bottom=0.16, wspace=0.62)

    ax = axes[0]
    im = ax.imshow(sad, extent=[-RANGE - 0.5, RANGE + 0.5, RANGE + 0.5, -RANGE - 0.5],
                   cmap="viridis", aspect="auto", origin="upper")
    ax.plot([best_dx], [best_dy], marker="o", ms=7, mfc="none", mec=S.RED, mew=1.4)
    ax.set_xlabel("水平位移 $dx$（像素）", fontsize=9.0)
    ax.set_ylabel("垂直位移 $dy$（像素）", fontsize=9.0)
    ax.set_xticks([-8, -4, 0, 4, 8])
    ax.set_yticks([-8, -4, 0, 4, 8])
    ax.tick_params(labelsize=8.2)
    ax.grid(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    cb.ax.tick_params(labelsize=7.8)
    ax.set_title("")

    ax2 = axes[1]
    xs = np.arange(-RANGE, RANGE + 1)
    ax2.plot(xs, sad[iy, :], marker="o", ms=3.2, color=S.DEEP, lw=1.2)
    ax2.plot([best_dx], [sad[iy, ix]], marker="o", ms=6, mfc="none", mec=S.RED, mew=1.3)
    ax2.set_xlabel("水平位移 $dx$（像素）", fontsize=9.0)
    ax2.set_ylabel("SAD", fontsize=9.0)
    ax2.set_xticks([-8, -4, 0, 4, 8])
    ax2.tick_params(labelsize=8.2)

    S.save(fig, "intro", "ch10", "fig10-2.png")


if __name__ == "__main__":
    main()
