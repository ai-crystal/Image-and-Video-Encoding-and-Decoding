# -*- coding: utf-8 -*-
"""图 19-3  V-PCC 的编码流程：点云 → 补丁 → 图集 → 视频编码 → 重建。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 2.45, ylim=(0, 41))

items = [
    ("点云输入\nxyz 与属性", S.DEEP_BG, S.DEEP),
    ("补丁分割\n按法向聚类", S.DEEP_BG, S.DEEP),
    ("图集打包\n三张平面图", S.DEEP_BG, S.DEEP),
    ("视频编码\nHEVC / VVC", S.DEEP_L, S.WHITE),
    ("视频解码\n三路视频流", S.DEEP_L, S.WHITE),
    ("反投影\n重建点云", S.DEEP_BG, S.DEEP),
]
w, gap, y0, h = 14.5, 1.8, 25.0, 14.0
centers = []
for i, (txt, fc, tc) in enumerate(items):
    x = 2.0 + i * (w + gap)
    S.box(ax, x, y0, w, h, txt, fc=fc, ec=S.DEEP, tc=tc, fs=8.2)
    centers.append(x + w / 2.0)

for i in range(len(items) - 1):
    x0 = 2.0 + i * (w + gap) + w
    S.arrow(ax, (x0 + 0.2, y0 + h / 2), (x0 + gap - 0.2, y0 + h / 2),
            color=S.DEEP, lw=1.1, mutation=8)

# 侧信息：补丁信息同时送给打包与重建
S.box(ax, 26.0, 4.0, 66.0, 9.0, "补丁信息：投影方向、在画布中的位置与偏移",
      fc=S.GOLD_L, ec=S.GOLD, tc=S.INK, fs=8.2)
S.arrow(ax, (centers[2], 13.4), (centers[2], 24.6), color=S.GOLD, lw=1.0,
        ls=(0, (3, 2)), mutation=8)
S.arrow(ax, (centers[5], 13.4), (centers[5], 24.6), color=S.GOLD, lw=1.0,
        ls=(0, (3, 2)), mutation=8)
S.label(ax, centers[2] - 1.6, 18.5, "侧信息", fs=8.0, color=S.GOLD, ha="right")

S.save(fig, "pro", "ch19", "fig19-3.png")
