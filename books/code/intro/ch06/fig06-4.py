# -*- coding: utf-8 -*-
"""图 6-4　MDCT 的正弦窗与 50% 重叠（由窗的定义式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

N = 16
n = np.arange(2 * N)
w = np.sin(np.pi / (2 * N) * (n + 0.5))      # 正弦窗，窗长 2N，帧移 N
print("w_n^2 + w_{n+N}^2 =", np.round(w[:N] ** 2 + w[N:] ** 2, 6))

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.15))
fig.subplots_adjust(left=0.075, right=0.985, top=0.96, bottom=0.18, wspace=0.24)

# (a) 三帧窗沿时间轴错开 N 个样点
ax = axes[0]
for m, col in [(0, S.DEEP), (1, S.GOLD), (2, S.TEAL)]:
    ax.plot(m * N + n, w, color=col, lw=1.5, label="第 %d 帧" % (m + 1))
ax.axvspan(N, 2 * N, color=S.LGRAY, alpha=0.45, lw=0, zorder=0)
ax.annotate("", xy=(N, 1.14), xytext=(2 * N, 1.14),
            arrowprops=dict(arrowstyle="<->", color=S.RED, lw=0.9))
ax.text(1.5 * N, 1.19, "重叠 $N$ 个样本", ha="center", va="bottom", fontsize=8.8, color=S.RED)
ax.set_xlim(0, 4 * N)
ax.set_ylim(0, 1.72)
ax.set_xticks([0, N, 2 * N, 3 * N, 4 * N])
ax.set_xticklabels(["0", "$N$", "$2N$", "$3N$", "$4N$"])
ax.set_yticks([0, 0.5, 1.0])
ax.set_xlabel("样本序号 $n$")
ax.set_ylabel("窗函数 $w_n$")
ax.legend(loc="upper right", frameon=True, framealpha=0.95,
          edgecolor=S.LGRAY, fontsize=8.2, handlelength=1.2, borderpad=0.3,
          labelspacing=0.25)
ax.text(0.025, 0.975, "（a）", transform=ax.transAxes, ha="left", va="top",
        fontsize=9.4, color=S.INK)

# (b) 重叠区内两帧的窗平方之和恒为 1
ax = axes[1]
s = np.arange(N)
head = w[:N] ** 2
tail = w[N:] ** 2
ax.plot(s, tail, color=S.DEEP, lw=1.5, label="$w_{n+N}^2$（前一帧尾部）")
ax.plot(s, head, color=S.GOLD, lw=1.5, label="$w_n^2$（后一帧头部）")
ax.plot(s, head + tail, color=S.RED, lw=1.2, ls=(0, (5, 2)), label="$w_n^2+w_{n+N}^2$")
ax.axhline(1.0, color=S.GRAY, lw=0.8, ls=":")
ax.text(0.5 * (N - 1), 1.05, "两帧之和恒为 1", ha="center", va="bottom", fontsize=8.6, color=S.RED)
ax.set_xlim(0, N - 1)
ax.set_ylim(0, 1.72)
ax.set_xticks([0, 4, 8, 12, 15])
ax.set_yticks([0, 0.5, 1.0])
ax.set_xlabel("重叠区内的样本序号 $n$")
ax.set_ylabel("窗平方")
ax.legend(loc="upper right", frameon=True, framealpha=0.95,
          edgecolor=S.LGRAY, fontsize=8.0, handlelength=1.2, borderpad=0.3,
          labelspacing=0.25)
ax.text(0.025, 0.975, "（b）", transform=ax.transAxes, ha="left", va="top",
        fontsize=9.4, color=S.INK)

S.save(fig, "intro", "ch06", "fig06-4.png")
