# -*- coding: utf-8 -*-
"""图 11-1  HEVC 33 个角度模式沿半周的扫描刻度与相邻角间隔。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import matplotlib.pyplot as plt
import figstyle as S

# HEVC 标准中的 intraPredAngle（单位 1/32 像素），模式 2~34
ANG = {2: 32, 3: 26, 4: 21, 5: 17, 6: 13, 7: 9, 8: 5, 9: 2, 10: 0,
       11: -2, 12: -5, 13: -9, 14: -13, 15: -17, 16: -21, 17: -26,
       18: -32, 19: -26, 20: -21, 21: -17, 22: -13, 23: -9, 24: -5, 25: -2,
       26: 0, 27: 2, 28: 5, 29: 9, 30: 13, 31: 17, 32: 21, 33: 26, 34: 32}
MODES = np.arange(2, 35)
TAN = np.array([ANG[m] for m in MODES]) / 32.0
DEG = np.degrees(np.arctan(TAN))
# 扫描刻度 t：0° 起于一条对角线，45° 为水平，90° 为另一条对角线，135° 为垂直，180° 为末条对角线
T = np.where(MODES <= 18, 45.0 - DEG, 135.0 + DEG)
GAP = np.diff(T)
print("min gap %.2f max gap %.2f" % (GAP.min(), GAP.max()))
print("gap near horizontal", np.round(GAP[6:10], 2))
print("T at modes 2,10,18,26,34:", np.round(T[[0, 8, 16, 24, 32]], 2))

S.setup()
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.8, 3.5),
                               gridspec_kw={"height_ratios": [0.78, 1.0], "hspace": 0.5})

# (a) 刻度尺
ax1.set_xlim(-3, 183)
ax1.set_ylim(0.1, 1.25)
ax1.axis("off")
ax1.plot([0, 180], [0.45, 0.45], color=S.INK, lw=0.9)
for m, t in zip(MODES, T):
    ax1.plot([t, t], [0.33, 0.57], color=S.DEEP, lw=0.8)
    ax1.text(t, 0.63, str(m), ha="center", va="bottom", rotation=90,
             fontsize=8.2, color=S.DEEP)
for t, name, ha in [(0, "对角线", "left"), (45, "水平", "center"), (90, "对角线", "center"),
                    (135, "垂直", "center"), (180, "对角线", "right")]:
    ax1.text(t, 0.28, name, ha=ha, va="top", fontsize=8.4, color=S.GOLD)
ax1.text(-3, 1.15, "(a) 角度模式的编号沿半周排列", ha="left", va="center",
         fontsize=8.6, color=S.INK)

# (b) 相邻模式的角度间隔
ax2.bar(MODES[:-1] + 0.5, GAP, width=0.62, color=S.DEEP_L, edgecolor=S.DEEP, lw=0.5)
ax2.set_xlim(1.5, 34.5)
ax2.set_ylim(0, 9)
ax2.set_xlabel("相邻模式之间的位置")
ax2.set_ylabel("角度间隔（度）")
ax2.set_xticks([2, 6, 10, 14, 18, 22, 26, 30, 34])
ax2.text(2.0, 7.7, "(b) 相邻模式的角度间隔", ha="left", va="center", fontsize=8.6, color=S.INK)
ax2.grid(axis="x", visible=False)

S.save(fig, "pro", "ch11", "fig11-1.png")
