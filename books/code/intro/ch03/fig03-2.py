# -*- coding: utf-8 -*-
"""图 3-2　掩蔽效应的示意模型：周围纹理越强，能察觉的对比度阈值越高。

模型：T(c) = T0 * (1 + (c / c0) ** p)，T0 = 0.4%，c0 = 5%，p = 0.7。
参数为教学设定，只用于说明掩蔽的定性趋势，不是测量数据。
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

T0, c0, p = 0.4, 5.0, 0.7


def thr(c):
    return T0 * (1.0 + (c / c0) ** p)


c = np.linspace(0, 60, 600)
fig, ax = S.canvas(6.4, 3.2)
ax.plot(c, thr(c), color=S.DEEP, lw=1.7)
ax.fill_between(c, 0, thr(c), color=S.DEEP_XL, alpha=0.55)
ax.text(45, 0.40, "阈值以下：察觉不到", fontsize=8.6, color=S.DEEP, ha="center")
ax.text(30, 2.55, "阈值以上：能看到", fontsize=8.6, color=S.INK, ha="center")
c1 = 20.0
ax.plot([c1], [thr(c1)], "o", ms=5.0, color=S.RED, zorder=5)
ax.annotate("周围对比度 20%% 时\n阈值升到 %.2f%%" % thr(c1),
            xy=(20.6, 1.42), xytext=(30, 1.02), fontsize=8.4, color=S.INK,
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.8,
                            mutation_scale=8, shrinkB=3))
ax.set_xlim(0, 60)
ax.set_ylim(0, 3.2)
ax.set_xlabel("周围纹理的对比度 $c$（%）")
ax.set_ylabel("可察觉的对比度阈值 $T$（%）")
ax.set_xticks([0, 10, 20, 30, 40, 50, 60])
fig.subplots_adjust(left=0.105, right=0.975, top=0.96, bottom=0.16)
S.save(fig, "intro", "ch03", "fig03-2.png")
for v in [0, 5, 10, 20, 40, 60]:
    print(v, round(float(thr(v)), 3))
