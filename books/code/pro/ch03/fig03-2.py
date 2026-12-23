# -*- coding: utf-8 -*-
"""图 3-2 标准正态分布下均匀、压扩、Lloyd-Max 与 Panter-Dite 的失真-码率曲线。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
from scipy.stats import norm
from scipy.optimize import minimize_scalar

LIM = 12.0
F2 = lambda t: norm.cdf(t) - t * norm.pdf(t)
C_PD = 2.7206990463513265      # (1/12) * (∫ p^{1/3} dx)^3，标准正态


def lloyd_max(N, iters=1500):
    b = np.r_[-LIM, norm.ppf(np.arange(1, N) / N), LIM]
    prob = np.diff(norm.cdf(b))
    y = -np.diff(norm.pdf(b)) / prob
    for _ in range(iters):
        b[1:-1] = 0.5 * (y[:-1] + y[1:])
        prob = np.diff(norm.cdf(b))
        yn = -np.diff(norm.pdf(b)) / prob
        if np.max(np.abs(yn - y)) < 1e-13:
            y = yn
            break
        y = yn
    b[1:-1] = 0.5 * (y[:-1] + y[1:])
    prob = np.diff(norm.cdf(b))
    mom1 = -np.diff(norm.pdf(b))
    mom2 = np.diff(F2(b))
    return float(np.sum(mom2 - 2 * y * mom1 + y * y * prob))


def uniform_dist(N, delta):
    """N 级均匀量化器（电平关于 0 对称、边界取中点）的失真。"""
    lv = -(N - 1) * delta / 2 + np.arange(N) * delta
    bd = np.r_[-LIM, 0.5 * (lv[:-1] + lv[1:]), LIM]
    prob = np.diff(norm.cdf(bd))
    mom1 = -np.diff(norm.pdf(bd))
    mom2 = np.diff(F2(bd))
    return float(np.sum(mom2 - 2 * lv * mom1 + lv * lv * prob))


def uniform_best(N):
    r = minimize_scalar(lambda d: uniform_dist(N, d), bounds=(0.5 / N, 12.0 / N),
                        method="bounded", options={"xatol": 1e-11})
    return float(r.fun), float(r.x)


def compand_dist(N):
    """g(x)=Phi(x/sqrt(3))：u 轴均匀取中点，展开后电平为 sqrt(3)*Phi^{-1}(u_i)。"""
    u = (np.arange(N) + 0.5) / N
    y = np.sqrt(3.0) * norm.ppf(u)
    bd = np.r_[-LIM, np.sqrt(3.0) * norm.ppf(np.arange(1, N) / N), LIM]
    prob = np.diff(norm.cdf(bd))
    mom1 = -np.diff(norm.pdf(bd))
    mom2 = np.diff(F2(bd))
    return float(np.sum(mom2 - 2 * y * mom1 + y * y * prob))


def main():
    fig, ax = S.canvas(6.5, 3.6)
    fig.subplots_adjust(left=0.105, right=0.98, top=0.965, bottom=0.155)
    R = np.linspace(1.0, 6.05, 200)
    ax.plot(R, 2.0 ** (-2 * R), color=S.GRAY, lw=1.1, ls=(0, (5, 3)),
            label="率失真下界 $2^{-2R}$")
    ax.plot(R, C_PD * 2.0 ** (-2 * R), color=S.DEEP, lw=1.5,
            label="Panter–Dite 式 (8)")

    Rs = np.arange(1, 7)
    lm = [lloyd_max(2 ** k) for k in Rs]
    uni = [uniform_best(2 ** k)[0] for k in Rs]
    comp_R = np.arange(3, 7)
    comp = [compand_dist(2 ** k) for k in comp_R]

    ax.plot(Rs, lm, "o", ms=5.2, color=S.TEAL, label="Lloyd–Max 迭代")
    ax.plot(Rs, uni, "s", ms=5.0, mfc="none", mec=S.GOLD, mew=1.3,
            label="均匀量化（步长数值优化）")
    ax.plot(comp_R, comp, "^", ms=5.6, color=S.RED, label="压扩 $g(x)=\\Phi(x/\\sqrt{3})$")

    ax.set_yscale("log")
    ax.set_xlim(0.95, 6.1)
    ax.set_ylim(1e-4, 1.3)
    ax.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1])
    ax.set_xticks([1, 2, 3, 4, 5, 6])
    ax.set_xlabel("码率 $R$（bit/样值）")
    ax.set_ylabel("失真 $D$（单位方差高斯源）")
    ax.legend(loc="lower left", frameon=False, fontsize=8.6, handlelength=1.8,
              labelspacing=0.35, borderaxespad=0.5)
    S.save(fig, "pro", "ch03", "fig03-2.png")

    for k, a, b, c in zip(Rs, lm, uni, [None, None] + comp):
        print("R=%d  LM=%.6g  uniform=%.6g  compand=%s" % (k, a, b, "%.6g" % c if c else "-"))


main()
