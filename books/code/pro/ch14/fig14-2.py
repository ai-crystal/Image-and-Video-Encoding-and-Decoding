# -*- coding: utf-8 -*-
"""图 14-3  概率估计器的收敛与跟踪（仿真：独立伯努利源，多次试验平均）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

TRIALS = 2000
rng = np.random.default_rng(2024)


def ema(seq, eta, p0=0.5):
    out = np.empty(len(seq))
    p = p0
    for i, b in enumerate(seq):
        p += eta * (b - p)
        out[i] = p
    return out


def count_est(seq):
    out = np.empty(len(seq))
    n1 = 0
    for i, b in enumerate(seq):
        n1 += b
        out[i] = (n1 + 0.5) / (i + 2.0)
    return out


def stepped(seq, p0=0.5):
    """AV1 式计数阶梯：rate = 3 + (c>15) + (c>31) + min(floor(log2 N),2)，N=2。"""
    out = np.empty(len(seq))
    p, c = p0, 0
    for i, b in enumerate(seq):
        rate = 3 + (1 if c > 15 else 0) + (1 if c > 31 else 0) + 1
        p += (b - p) / (1 << rate)
        c = min(c + 1, 32)
        out[i] = p
    return out


NS = np.unique(np.round(np.logspace(np.log10(4), np.log10(2048), 36)).astype(int))
P = 0.15
NAMES = ["计数更新", "固定步长 1/16", "固定步长 1/64", "计数阶梯"]
FUNCS = [count_est, lambda s: ema(s, 1 / 16), lambda s: ema(s, 1 / 64), stepped]
err = {k: [] for k in NAMES}
for _ in range(TRIALS):
    seq = (rng.random(2048) < P).astype(float)
    for name, fn in zip(NAMES, FUNCS):
        err[name].append(np.abs(fn(seq)[NS - 1] - P))
for k in err:
    err[k] = np.mean(err[k], axis=0)
    print(k, "err@64 %.3f @2048 %.3f" % (err[k][np.argmin(abs(NS - 64))], err[k][-1]))

# 非平稳：前 1024 个符号 p=0.10，之后 p=0.45
N, SW = 2400, 1024
tr = {k: [] for k in NAMES}
for _ in range(60):
    seq = np.concatenate([(rng.random(SW) < 0.10).astype(float),
                          (rng.random(N - SW) < 0.45).astype(float)])
    for name, fn in zip(NAMES, FUNCS):
        tr[name].append(fn(seq))
for k in tr:
    tr[k] = np.mean(tr[k], axis=0)
    print(k, "value at 1300 %.3f" % tr[k][1300])

S.setup()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.9),
                               gridspec_kw={"width_ratios": [1.0, 1.0], "wspace": 0.30})
cols = {"计数更新": S.DEEP, "固定步长 1/16": S.GOLD, "固定步长 1/64": S.GREEN, "计数阶梯": S.TEAL}

for k in NAMES:
    ax1.plot(NS, err[k], color=cols[k], lw=1.3, label=k, marker="o", ms=2.4)
ax1.set_xscale("log")
ax1.set_xlim(3, 3000)
ax1.set_ylim(0, 0.40)
ax1.set_xlabel("已观测的符号数 $n$")
ax1.set_ylabel("平均绝对误差")
ax1.legend(frameon=False, fontsize=7.8, loc="upper right")
ax1.text(0.0, 1.03, "(a) 平稳源 $p=0.15$", transform=ax1.transAxes, ha="left", va="bottom", fontsize=8.6)

t = np.arange(1, N + 1)
for k in NAMES:
    ax2.plot(t, tr[k], color=cols[k], lw=1.2, label=k)
ax2.axvline(SW, color=S.RED, lw=0.8, ls="--")
ax2.text(SW + 60, 0.55, "源从 0.10 切到 0.45", fontsize=8.0, color=S.RED, ha="left", va="top")
ax2.set_xlim(0, N)
ax2.set_ylim(0, 0.6)
ax2.set_xlabel("符号序号")
ax2.set_ylabel("概率估计")
ax2.text(0.0, 1.03, "(b) 非平稳源：切换后的跟踪", transform=ax2.transAxes, ha="left", va="bottom",
         fontsize=8.6)

S.save(fig, "pro", "ch14", "fig14-2.png")
