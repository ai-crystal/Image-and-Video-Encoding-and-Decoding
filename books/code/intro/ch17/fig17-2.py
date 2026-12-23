# -*- coding: utf-8 -*-
"""图 17-2　拉格朗日乘子与工作点：高斯信源 R(D)=0.5*log2(1/D) 的三条切线。

曲线由公式计算（sigma^2 = 1），切线斜率 -lambda，切点 D = 1/(2*lambda*ln2)。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

LAMS = [(2.0, (0, (5, 3))), (10.0, (0, (1.5, 2.5))), (100.0, (0, (6, 2, 1.5, 2)))]


def main() -> None:
    fig, ax = S.canvas(6.4, 3.6)
    d = np.linspace(0.004, 1.0, 600)
    r = 0.5 * np.log2(1.0 / d)
    ax.plot(d, r, color=S.DEEP, lw=1.8,
            label=r"$R(D)=\frac{1}{2}\log_2(1/D)$")

    for lam, dash in LAMS:
        d0 = 1.0 / (2 * lam * np.log(2))
        r0 = 0.5 * np.log2(1.0 / d0)
        da = max(0.0, d0 - (3.98 - r0) / lam) if r0 < 3.98 else d0
        db = min(1.0, d0 + r0 / lam)
        dd = np.array([da, db])
        ax.plot(dd, r0 - lam * (dd - d0), color=S.GOLD, lw=1.1, ls=dash,
                label=r"$\lambda=%d$ 的等损失线" % lam)
        ax.plot([d0], [r0], "o", color=S.RED, ms=4.5, zorder=5)

    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 4.0)
    ax.set_xlabel(r"失真 $D$（均方误差，$\sigma^2=1$）")
    ax.set_ylabel("码率 $R$ / (bit/样本)")
    ax.legend(loc="upper right", frameon=False, fontsize=8.8, handlelength=2.6)
    S.save(fig, "intro", "ch17", "fig17-2.png")


if __name__ == "__main__":
    main()
