# -*- coding: utf-8 -*-
"""图 9-3　原始信号与预测残差的分布（仿真）。

用 AR(1) 模型 x_n = 0.95 x_{n-1} + e_n 生成 20 万个样本，新息 e_n 服从尺度 b = 1
的拉普拉斯分布；预测取 x_hat_n = 0.95 x_{n-1}，残差就是新息本身。直方图按密度
归一化，曲线分别是同均值同方差的拉普拉斯与高斯拟合。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

RHO = 0.95
B = 1.0
N = 200000


def ent(v):
    _, c = np.unique(np.round(v).astype(int), return_counts=True)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def main() -> None:
    rng = np.random.default_rng(20241223)
    e = rng.laplace(0.0, B, N)
    x = np.zeros(N)
    for i in range(1, N):
        x[i] = RHO * x[i - 1] + e[i]
    x = x[1:]
    r = x - RHO * np.concatenate([[0.0], x[:-1]])

    print("std x = %.3f  std r = %.3f" % (x.std(), r.std()))
    print("H(x) = %.3f bit  H(r) = %.3f bit" % (ent(x), ent(r)))

    S.setup()
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.0))
    fig.subplots_adjust(left=0.075, right=0.985, top=0.95, bottom=0.155, wspace=0.24)

    for ax, data, name, lim, both in [
        (axes[0], x, "原始信号 $x_n$", (-18, 18), False),
        (axes[1], r, "预测残差 $e_n$", (-8, 8), True),
    ]:
        ax.hist(data, bins=np.linspace(lim[0], lim[1], 73), density=True,
                color=S.DEEP_BG, edgecolor=S.DEEP_L, linewidth=0.4)
        t = np.linspace(lim[0], lim[1], 400)
        s = data.std()
        b = s / np.sqrt(2.0)
        if both:
            ax.plot(t, np.exp(-np.abs(t) / b) / (2 * b), color=S.DEEP, lw=1.4,
                    label="拉普拉斯拟合")
        ax.plot(t, np.exp(-t ** 2 / (2 * s ** 2)) / (np.sqrt(2 * np.pi) * s),
                color=S.GOLD, lw=1.2, ls="--", label="同方差高斯")
        ax.set_xlim(*lim)
        ax.set_ylim(0, ax.get_ylim()[1] * 1.36)
        ax.set_xlabel("幅度", fontsize=9.5)
        ax.set_ylabel("概率密度", fontsize=9.5)
        ax.tick_params(labelsize=8.5)
        ax.text(0.03, 0.96, "%s\n$\\sigma$ = %.2f，$H$ ≈ %.2f bit" % (name, s, ent(data)),
                transform=ax.transAxes, va="top", ha="left", fontsize=8.4, color=S.INK)
        ax.legend(loc="upper right", fontsize=8.0, frameon=False, ncol=1)

    S.save(fig, "intro", "ch09", "fig09-3.png")


if __name__ == "__main__":
    main()
