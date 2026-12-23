# -*- coding: utf-8 -*-
"""图 10-4  单音掩蔽的阈值曲线（Zwicker 的 Bark 刻度 + 不对称扩展 + Terhardt 静听阈）。

模型：掩蔽音 1 kHz、60 dB SPL；掩蔽阈值按 Bark 刻度线性下降，低频侧 27 dB/Bark，
高频侧 12 dB/Bark（取 Zwicker 给出的 10～17 dB/Bark 的中值），在掩蔽音处不超过掩蔽音电平；
静听阈用 Terhardt (1979) 的近似式；两者按能量相加。全部由公式计算，属于仿真示意。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator


def bark(f):
    """Zwicker–Terhardt 的 Bark 刻度近似，f 单位 Hz。"""
    return 13.0 * np.arctan(0.00076 * f) + 3.5 * np.arctan((f / 7500.0) ** 2)


def quiet_threshold(f):
    """Terhardt (1979) 的静听阈近似，f 单位 kHz，返回 dB SPL。"""
    fk = f / 1000.0
    return 3.64 * fk ** (-0.8) - 6.5 * np.exp(-0.6 * (fk - 3.3) ** 2) + 1e-3 * fk ** 4


F_MASK = 1000.0
L_MASK = 60.0
S_LOW = 27.0      # 低频侧斜率 dB/Bark
S_UP = 12.0       # 高频侧斜率 dB/Bark

f_hz = np.logspace(np.log10(50.0), np.log10(16000.0), 4000)
f = f_hz / 1000.0            # 画图用的横轴单位是 kHz
z = bark(f_hz)
zm = bark(F_MASK)

dz = z - zm
mask = L_MASK - np.where(dz < 0, S_LOW * (-dz), S_UP * dz)
mask = np.minimum(mask, L_MASK)
quiet = quiet_threshold(f_hz)
total = 10.0 * np.log10(10.0 ** (quiet / 10.0) + 10.0 ** (mask / 10.0))

S.setup()
fig, ax = S.canvas(6.8, 3.7)
fig.subplots_adjust(left=0.095, right=0.985, top=0.965, bottom=0.165)

ax.set_xscale("log")
ax.set_xlim(0.05, 16)
ax.set_ylim(-30, 80)

ax.fill_between(f, total, 80, color=S.DEEP_BG, alpha=0.9, lw=0,
                label="阈值以上为掩蔽区", zorder=0)
ax.plot(f, quiet, color=S.GRAY, lw=1.2, ls="--", label="静听阈（Terhardt 近似）", zorder=2)
ax.plot(f, mask, color=S.GOLD, lw=1.1, ls=":", label="掩蔽阈值（仅掩蔽音）", zorder=2)
ax.plot(f, total, color=S.DEEP, lw=1.8, label="合成阈值", zorder=3)

ax.plot([F_MASK / 1000.0], [L_MASK], marker="o", ms=4.5, color=S.RED, zorder=5)
S.label(ax, 1.22, 69, "掩蔽音 1 kHz、60 dB", fs=8.6, color=S.RED, ha="left")

# 两侧斜率标注
S.arrow(ax, (0.28, 66), (0.80, 28), color=S.DEEP_L, lw=0.9, rad=0.0, shrinkA=2, shrinkB=2)
S.label(ax, 0.07, 70, "低频侧 -27 dB/Bark", fs=8.6, color=S.DEEP, ha="left")
S.arrow(ax, (2.35, 48), (1.45, 31), color=S.DEEP_L, lw=0.9, rad=0.0, shrinkA=2, shrinkB=2)
S.label(ax, 2.45, 52, "高频侧 -12 dB/Bark", fs=8.6, color=S.DEEP, ha="left")

ax.set_xlabel("频率 / kHz")
ax.set_ylabel("声压级 / dB")
ax.set_xticks([0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 16])
ax.set_xticklabels(["0.05", "0.1", "0.2", "0.5", "1", "2", "5", "10", "16"])
ax.xaxis.set_minor_locator(NullLocator())
ax.tick_params(axis="both", labelsize=9.2)
ax.grid(True, which="major", color=S.LGRAY, lw=0.5, alpha=0.7)
ax.set_axisbelow(True)

leg = ax.legend(loc="lower left", fontsize=8.6, frameon=True, framealpha=0.95,
                borderpad=0.4, handlelength=2.0, labelspacing=0.3)
leg.get_frame().set_edgecolor(S.LGRAY)
leg.get_frame().set_linewidth(0.6)

S.save(fig, "pro", "ch10", "fig10-4.png")
print("Bark(1 kHz)=%.2f, 2 kHz 处掩蔽阈值 %.1f dB, 合成阈值 %.1f dB"
      % (zm, np.interp(2.0, f, mask), np.interp(2.0, f, total)))
