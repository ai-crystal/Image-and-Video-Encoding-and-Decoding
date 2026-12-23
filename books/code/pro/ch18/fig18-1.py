# -*- coding: utf-8 -*-
"""图 18-1　解码端缓冲区的 CPB 水位变化（漏桶模型仿真示意）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

fig, ax = S.canvas(6.7, 3.0)

fps = 30.0
pat = [180, 70, 35, 35, 70, 35, 35, 70, 35, 35, 70, 35]   # kbit，一个 GOP
b = np.array(pat * 4, float)
mean = b.mean()
R_full = mean * fps                # 与内容平均码率相等的恒定到达速率

t = (np.arange(len(b)) + 1) / fps

def level(R, init):
    # 恒定速率到达，每帧在解码时刻一次性取走 b_i
    return init + R * t - np.cumsum(b)

L1 = level(R_full, 260.0)
L2 = np.maximum(level(1600.0, 260.0), 0.0)
print("L1 min/max:", L1.min().round(1), L1.max().round(1), " L2 end:", L2[-1].round(1))

ax.axhline(400, color=S.RED, lw=1.0, ls="--")
ax.axhline(0, color=S.RED, lw=1.0, ls="--")
ax.fill_between([0, t[-1]], 400, 470, color=S.RED_L, alpha=0.7, lw=0)
ax.fill_between([0, t[-1]], -70, 0, color=S.RED_L, alpha=0.7, lw=0)
ax.text(0.02, 443, "上溢：缓冲区装不下", fontsize=9.5, color=S.RED)
ax.text(0.02, -55, "下溢：解码端取不到数据", fontsize=9.5, color=S.RED)

ax.plot(t, L1, "-o", ms=3.0, lw=1.2, color=S.DEEP, label="到达码率与内容匹配")
ax.plot(t, L2, "-s", ms=2.6, lw=1.2, color=S.GOLD, label="到达码率偏低（1600 kbit/s）")

ax.set_xlim(0, t[-1])
ax.set_ylim(-70, 470)
ax.set_xlabel("时间 / s")
ax.set_ylabel("缓冲区中的数据量 / kbit")
ax.legend(loc="upper right", bbox_to_anchor=(1.0, 0.82), fontsize=9.5, frameon=True,
          facecolor="white", edgecolor="none", framealpha=0.95)
ax.annotate("I 帧解码取走的数据多，水位骤降", xy=(t[0], L1[0]), xytext=(0.06, 320),
            fontsize=9.5, color=S.DEEP,
            arrowprops=dict(arrowstyle="->", color=S.DEEP, lw=0.8))

S.save(fig, "pro", "ch18", "fig18-1.png")
