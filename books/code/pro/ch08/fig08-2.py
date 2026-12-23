# -*- coding: utf-8 -*-
"""图 8-2  CDF 5/3 与 CDF 9/7 的尺度函数与小波函数（由提升步骤做级联迭代计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt

# ---- 9/7 提升系数（与 JPEG 2000 一致）----
ALPHA = -1.586134342059924
BETA = -0.052980118572961
GAMMA = 0.882911075530934
DELTA = 0.443506852043971
KK = 1.230174104914001


def inv53(a, d):
    """5/3 的一级反变换（实数版，求函数形状时不用取整）。"""
    ev = a - (np.roll(d, 1) + d) / 4.0
    evn = np.roll(ev, -1)
    x = np.empty(2 * len(a))
    x[0::2] = ev
    x[1::2] = d + (ev + evn) / 2.0
    return x


def inv97(a, d):
    """9/7 的一级反变换。"""
    a = a / KK
    d = d * KK
    a = a - DELTA * (np.roll(d, 1) + d)
    d = d - GAMMA * (a + np.roll(a, -1))
    a = a - BETA * (np.roll(d, 1) + d)
    d = d - ALPHA * (a + np.roll(a, -1))
    x = np.empty(2 * len(a))
    x[0::2] = a
    x[1::2] = d
    return x


def cascade(inv, levels=5, coarse=16, detail_level=0):
    """把单位脉冲放在指定层的系数上，逐级反变换得到尺度/小波函数。"""
    a = np.zeros(coarse)
    d = np.zeros(coarse)
    if detail_level == 0:
        a[coarse // 2] = 1.0
    else:
        d[coarse // 2] = 1.0
    for j in range(levels):
        dd = d if j == 0 else np.zeros_like(a)
        a = inv(a, dd)
    return a


phi53 = cascade(inv53, detail_level=0)
psi53 = cascade(inv53, detail_level=1)
phi97 = cascade(inv97, detail_level=0)
psi97 = cascade(inv97, detail_level=1)

# 幅度按尺度函数峰值归一，只比较形状
s53 = phi53.max()
s97 = phi97.max()
phi53, psi53 = phi53 / s53, psi53 / s53
phi97, psi97 = phi97 / s97, psi97 / s97

S.setup()
fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.7))
fig.subplots_adjust(left=0.09, right=0.985, top=0.93, bottom=0.19, wspace=0.24)

for ax, y53, y97, name, loc in ((axes[0], phi53, phi97, "尺度函数", "upper right"),
                                (axes[1], psi53, psi97, "小波函数", "upper left")):
    n = len(y53)
    x = np.arange(n) - n / 2 + 0.5
    c = int(round((x * y97 ** 2).sum() / (y97 ** 2).sum()))
    x97 = x - c
    c53 = int(round((x * y53 ** 2).sum() / (y53 ** 2).sum()))
    x53 = x - c53
    ax.axhline(0, color=S.LGRAY, lw=0.7, zorder=0)
    ax.plot(x53, y53, color=S.DEEP, lw=1.4, label="CDF 5/3")
    ax.plot(x97, y97, color=S.GOLD, lw=1.4, label="CDF 9/7")
    ax.set_xlim(-58, 58)
    ax.set_xlabel("最细尺度的样本位置")
    ax.set_ylabel(name + "取值")
    ax.legend(fontsize=9.0, frameon=False, loc=loc)

S.save(fig, "pro", "ch08", "fig08-2.png")
print("phi53 max %.3f  phi97 raw max %.3f  psi53 min %.3f  psi97 min %.3f"
      % (s53, s97, psi53.min(), psi97.min()))
