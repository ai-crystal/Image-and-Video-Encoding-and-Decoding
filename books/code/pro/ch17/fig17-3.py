# -*- coding: utf-8 -*-
"""图 17-3　AV1 的工具地图（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 2.95, ylim=(1.8, 46.8))

cols = [
    ("预测", S.DEEP, ["56 个方向角度", "平滑、Paeth、DC", "CFL 色度预测",
                     "7 个参考帧", "复合预测：加权", "OBMC 与扭曲运动"]),
    ("变换与量化", S.GOLD, ["DCT、ADST、恒等", "水平或垂直翻转", "尺寸 4 到 64",
                         "变换集按模式选", "自适应量化"]),
    ("熵编码", S.TEAL, ["多符号区间编码", "15 位区间寄存器", "CDF 计数更新",
                      "邻块上下文", "调色板与块内拷贝"]),
    ("环路滤波", S.GREEN, ["去块滤波", "CDEF 方向增强", "环路恢复：维纳",
                        "环路恢复：自引导", "胶片颗粒合成"]),
]

x0, cw, gap = 1.6, 22.3, 2.2
for i, (name, color, items) in enumerate(cols):
    x = x0 + i * (cw + gap)
    S.rect(ax, x, 7.0, cw, 30.5, fc="white", ec=color, lw=0.8, zorder=1)
    S.box(ax, x, 37.5, cw, 8.0, name, fc=color, ec=color, tc="white", fs=9.0, weight="bold")
    yy = 33.4
    for it in items:
        S.label(ax, x + 1.3, yy, "·", fs=8.4, color=color, ha="left")
        S.label(ax, x + 2.7, yy, it, fs=8.0, color=S.INK, ha="left")
        yy -= 4.9

S.label(ax, 50.0, 3.2, "AV1 的工具按预测、变换、熵编码与环路滤波四类组织，编码器按率失真决策选用", fs=8.2, color=S.GRAY)

S.save(fig, "pro", "ch17", "fig17-3.png")
