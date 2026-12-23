# -*- coding: utf-8 -*-
"""图 18-3　幂模型下的 R-Q 关系（公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

fig, ax = S.canvas(6.7, 3.0)

QP = np.arange(8, 52)
Qstep = 0.625 * 2.0 ** (QP / 6.0)

# 幂模型 R = alpha * Qstep^beta，在 QP=24 处归一化为 2000 kbit/s
for beta, color, ls in [(-0.8, S.GOLD, "--"), (-1.0, S.DEEP, "-"), (-1.2, S.TEAL, "-.")]:
    alpha = 2000.0 / (10.0 ** beta)
    R = alpha * Qstep ** beta
    ax.semilogy(QP, R, ls=ls, color=color, lw=1.3, label=r"$\beta=%s$" % ("-1.0" if beta == -1.0 else str(beta)))

ax.axvline(24, color=S.LGRAY, lw=0.8, ls=":")
ax.plot([24], [2000], "o", color=S.DEEP, ms=4.5)
ax.annotate("QP=24，步长 10\n对应 2000 kbit/s", xy=(24, 2000), xytext=(8.8, 330),
            fontsize=9.5, color=S.DEEP,
            arrowprops=dict(arrowstyle="->", color=S.DEEP, lw=0.8))

ax.plot([36], [500], "o", color=S.DEEP, ms=4.5)
ax.annotate("QP=36 时降到 500 kbit/s", xy=(36, 500), xytext=(31, 60),
            fontsize=9.5, color=S.DEEP,
            arrowprops=dict(arrowstyle="->", color=S.DEEP, lw=0.8))

ax.set_xlim(8, 51)
ax.set_ylim(20, 22000)
ax.set_xlabel("量化参数 QP")
ax.set_ylabel("码率 / (kbit/s)")
ax.legend(loc="upper right", fontsize=9.5, frameon=False)
ax.grid(True, which="both", alpha=0.35)

S.save(fig, "pro", "ch18", "fig18-2.png")
