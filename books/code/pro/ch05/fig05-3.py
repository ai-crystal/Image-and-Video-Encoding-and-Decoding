# -*- coding: utf-8 -*-
"""图 5-3 亚像素插值滤波器的幅频响应（系数取标准表，响应由公式计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt

# HEVC 8 抽头 DCT-IF 在 1/4、2/4、3/4 像素位置的系数（和为 64）
HEVC = {
    0.25: np.array([-1, 4, -10, 58, 17, -5, 1, 0]) / 64.0,
    0.50: np.array([-1, 4, -11, 40, 40, -11, 4, -1]) / 64.0,
    0.75: np.array([0, 1, -5, 17, 58, -10, 4, -1]) / 64.0,
}
# H.264 6 抽头半像素滤波器的系数（和为 32）
H264 = np.array([1, -5, 20, 20, -5, 1]) / 32.0

f = np.linspace(0, 0.5, 400)


def mag(h, f):
    k = np.arange(len(h))
    return np.abs(np.sum(h[None, :] * np.exp(-2j * np.pi * f[:, None] * k[None, :]), axis=1))


fig, ax = S.canvas(6.5, 3.5)
ax.axhline(1.0, color=S.GRAY, lw=1.0, ls=(0, (5, 3)), label="理想插值")
ax.plot(f, mag(HEVC[0.50], f), color=S.DEEP, lw=1.6, label="HEVC 8 抽头，半像素")
ax.plot(f, mag(HEVC[0.25], f), color=S.TEAL, lw=1.3, ls="--", label="HEVC 8 抽头，1/4 像素")
ax.plot(f, mag(H264, f), color=S.GOLD, lw=1.3, ls="-.", label="H.264 6 抽头，半像素")
ax.set_xlim(0, 0.5)
ax.set_ylim(-0.02, 1.10)
ax.set_xlabel("归一化频率（周期/采样）")
ax.set_ylabel("幅频响应 $|H(f)|$")
ax.legend(loc="lower left", frameon=False, fontsize=9.0, handlelength=2.0,
          bbox_to_anchor=(0.02, 0.02))
S.save(fig, "pro", "ch05", "fig05-3.png")
