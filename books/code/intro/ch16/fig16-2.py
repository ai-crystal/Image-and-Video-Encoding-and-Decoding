# -*- coding: utf-8 -*-
"""图 16-2　恒定码率模式下缓冲区水位与 QP 随帧号的变化（仿真模型）。

模型：目标 3 Mbit/s、30 fps，每帧目标 100 kbit；缓冲容量 1 秒码率（375 kB），目标水位一半；
每帧比特数 b = k * c * 2^(-QP/6)，c 为复杂度（第 40 帧跳变并叠加固定种子的随机扰动）；
QP 由水位偏差决定：QP = round(6*log2(k*c/Teff))，Teff 取 T + 0.35*(Bt - B) 并截在 0.6T 到 1.6T 之间。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

N, FPS, RATE = 120, 30.0, 3.0e6
T = RATE / FPS
BMAX = RATE
BT = BMAX / 2
BETA = 0.35


def complexity():
    n = np.arange(N)
    c = 0.9 + 0.15 * np.sin(2 * np.pi * n / 45.0)
    c[40:52] = 2.6 - 0.08 * np.arange(12)
    c[52:] = 1.15
    rng = np.random.default_rng(7)
    return c, np.maximum(c * (1 + 0.22 * rng.standard_normal(N)), 0.35)


def run_cbr(c, cj):
    k = T * 2 ** (28 / 6)
    B, buf, qps, bits = BT, [], [], []
    for i in range(N):
        teff = float(np.clip(T + BETA * (BT - B), 0.6 * T, 1.6 * T))
        q = int(np.clip(np.round(6 * np.log2(k * c[i] / teff)), 10, 45))
        b = k * cj[i] * 2 ** (-q / 6)
        B = min(max(B + b - T, 0.0), BMAX)
        buf.append(B)
        qps.append(q)
        bits.append(b)
    return np.array(buf), np.array(qps), np.array(bits)


def main() -> None:
    c, cj = complexity()
    buf, qp, bits = run_cbr(c, cj)
    frames = np.arange(N)

    S.setup()
    fig, (ax, ax2) = plt.subplots(2, 1, sharex=True, figsize=(6.6, 4.3),
                                  gridspec_kw={"height_ratios": [1.55, 1.0]})
    fig.subplots_adjust(left=0.115, right=0.975, top=0.97, bottom=0.115, hspace=0.12)

    ax.fill_between(frames, 0, buf / 8e3, color=S.DEEP_XL, zorder=1)
    ax.plot(frames, buf / 8e3, color=S.DEEP, lw=1.4, zorder=3)
    ax.axhline(BT / 8e3, color=S.GOLD, lw=1.0, ls="--", zorder=2)
    ax.axhline(BMAX / 8e3, color=S.RED, lw=1.0, ls=":", zorder=2)
    ax.text(1.5, BT / 8e3 + 14, "目标水位 187.5 kB", fontsize=8.6, color=S.GOLD)
    ax.text(1.5, BMAX / 8e3 - 30, "缓冲容量 375 kB（1 秒码率）", fontsize=8.6, color=S.RED)
    ax.set_ylim(0, 420)
    ax.set_ylabel("缓冲水位 / kB")
    ax.axvline(40, color=S.GRAY, lw=0.8, ls="-.", zorder=1)
    ax.text(41.5, 392, "第 40 帧场景切换", fontsize=8.6, color=S.GRAY)

    ax2.plot(frames, qp, color=S.TEAL, lw=1.3, drawstyle="steps-mid")
    ax2.set_ylim(10, 42)
    ax2.set_xlim(0, N - 1)
    ax2.set_ylabel("QP", color=S.TEAL)
    ax2.tick_params(axis="y", colors=S.TEAL)
    ax2.axvline(40, color=S.GRAY, lw=0.8, ls="-.", zorder=1)
    ax2.set_xlabel("帧序号")

    S.save(fig, "intro", "ch16", "fig16-2.png")
    print("buffer kB %.0f..%.0f, QP %d..%d, rate %.2f Mbit/s"
          % (buf.min() / 8e3, buf.max() / 8e3, qp.min(), qp.max(),
             bits.mean() * FPS / 1e6))


if __name__ == "__main__":
    main()
