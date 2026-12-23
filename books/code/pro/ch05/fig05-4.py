# -*- coding: utf-8 -*-
"""图 5-4 基音估计的自相关函数与长时预测的残差能量（谐波合成浊音，公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

fs = 8000
T0 = 80                      # 基音周期 80 样本，对应 100 Hz
rng = np.random.default_rng(11)
n = np.arange(320)
# 浊音：12 次谐波，幅度按 1/k 衰减，再叠少量白噪声（信噪比约 20 dB）
voiced = sum(np.sin(2 * np.pi * k * n / T0 + 0.3 * k) / k for k in range(1, 13))
voiced = voiced / np.sqrt(np.mean(voiced ** 2))
voiced = voiced + rng.normal(0, 0.1, len(n))
# 清音：白噪声
unvoiced = rng.normal(0, 1, len(n))


def norm_acf(x, lags):
    """归一化自相关：每个滞后只用重叠部分，并各自除以重叠部分的能量。"""
    out = []
    for t in lags:
        a = x[t:]
        b = x[:len(x) - t]
        out.append(np.dot(a, b) / np.sqrt(np.dot(a, a) * np.dot(b, b)))
    return np.array(out)


lags = np.arange(1, 301)
rv = norm_acf(voiced, lags)
ru = norm_acf(unvoiced, lags)

fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.2))
fig.subplots_adjust(left=0.075, right=0.975, top=0.90, bottom=0.17, wspace=0.30)

ax = axes[0]
ax.axhline(0, color=S.GRAY, lw=0.7)
ax.plot(lags, rv, color=S.DEEP, lw=1.5, label="浊音（谐波合成）")
ax.plot(lags, ru, color=S.GOLD, lw=1.1, ls="--", label="清音（白噪声）")
for t in (80, 160, 240):
    ax.axvline(t, color=S.LGRAY, lw=0.8, ls=":", zorder=0)
ax.set_xlim(0, 300)
ax.set_ylim(-1.1, 1.5)
ax.set_xlabel("滞后 $\\tau$（样本）")
ax.set_ylabel("归一化自相关 $\\rho(\\tau)$")
ax.legend(loc="upper center", ncol=2, frameon=False, fontsize=8.6, handlelength=1.6,
          columnspacing=1.0, borderaxespad=0.2)
ax.set_title("(a) 浊音与清音的自相关", fontsize=9.6, color=S.INK, pad=4)

ax = axes[1]
res = 1 - rv ** 2
ax.plot(lags, res, color=S.TEAL, lw=1.5)
for t in (80, 160, 240):
    ax.axvline(t, color=S.LGRAY, lw=0.8, ls=":", zorder=0)
    j = t - 1
    ax.plot([t], [res[j]], marker="o", ms=4.2, color=S.RED, zorder=5)
    ax.annotate("%.3f" % res[j], xy=(t, res[j]), xytext=(t + 8, res[j] + 0.10),
                fontsize=8.4, color=S.RED,
                arrowprops=dict(arrowstyle="-", color=S.RED, lw=0.6))
ax.set_xlim(0, 300)
ax.set_ylim(0, 1.02)
ax.set_xlabel("滞后 $T$（样本）")
ax.set_ylabel("残差能量比 $E(T)/R_e(0)$")
ax.set_title("(b) 长时预测的残差能量", fontsize=9.6, color=S.INK, pad=4)

S.save(fig, "pro", "ch05", "fig05-4.png")
print("rho(80), rho(160), rho(240) =", rv[79], rv[159], rv[239])
