# -*- coding: utf-8 -*-
"""图 16-3　固定 QP 与恒定码率两种模式下每帧比特数的对比（仿真模型）。

模型与图 16-2 相同：b = k * c * 2^(-QP/6)，c 为复杂度（第 40 帧跳变并叠加固定种子的扰动）。
固定 QP 取 28；恒定码率按水位偏差逐帧调整 QP，目标每帧 100 kbit（3 Mbit/s，30 fps）。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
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
    B, qps, bits = BT, [], []
    for i in range(N):
        teff = float(np.clip(T + BETA * (BT - B), 0.6 * T, 1.6 * T))
        q = int(np.clip(np.round(6 * np.log2(k * c[i] / teff)), 10, 45))
        b = k * cj[i] * 2 ** (-q / 6)
        B = min(max(B + b - T, 0.0), BMAX)
        qps.append(q)
        bits.append(b)
    return np.array(qps), np.array(bits)


def main() -> None:
    c, cj = complexity()
    qp, cbr = run_cbr(c, cj)
    fixed = T * 2 ** (28 / 6) * cj * 2 ** (-28 / 6)
    frames = np.arange(N)

    fig, ax = S.canvas(6.6, 3.4)
    ax.plot(frames, fixed / 1e3, color=S.GOLD, lw=1.1, ls="--",
            label="固定 QP=28")
    ax.plot(frames, cbr / 1e3, color=S.DEEP, lw=1.2,
            label="恒定码率（逐帧调 QP）")
    ax.axhline(T / 1e3, color=S.GRAY, lw=0.9, ls=":",
               label="每帧目标 100 kbit")
    ax.axvline(40, color=S.GRAY, lw=0.8, ls="-.", zorder=1)
    ax.text(39.0, 302, "第 40 帧场景切换", fontsize=8.6, color=S.GRAY, ha="right")
    ax.set_xlim(0, N - 1)
    ax.set_ylim(0, 330)
    ax.set_xlabel("帧序号")
    ax.set_ylabel("每帧比特数 / kbit")
    ax.legend(loc="upper right", frameon=False, fontsize=8.6, ncol=1,
              handlelength=2.2)
    S.save(fig, "intro", "ch16", "fig16-3.png")
    print("fixed mean %.0f kbit, max %.0f kbit (%.2f Mbit/s); cbr mean %.0f kbit, "
          "max %.0f kbit (%.2f Mbit/s)"
          % (fixed.mean() / 1e3, fixed.max() / 1e3, fixed.max() * FPS / 1e6,
             cbr.mean() / 1e3, cbr.max() / 1e3, cbr.max() * FPS / 1e6))


if __name__ == "__main__":
    main()
