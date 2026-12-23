# -*- coding: utf-8 -*-
"""图 11-3  MIP（矩阵加权帧内预测）的流程示意。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 2.9)

y0, h = 26, 14
b1 = (2, y0, 20, h)
b2 = (26, y0, 21, h)
b3 = (51, y0, 23, h)
b4 = (78, y0, 20, h)

S.box(ax, *b1, "相邻样本\n（上边与左边）", fc=S.DEEP_BG)
S.box(ax, *b2, "平均与下采样\n4 或 8 个样本", fc=S.BG)
S.box(ax, *b3, "矩阵乘与偏置\n$A\u00b7v + b$", fc=S.GOLD_L, ec=S.GOLD, tc=S.INK)
S.box(ax, *b4, "插值上采样\n得到预测块", fc=S.GREEN_L, ec=S.GREEN)

S.arrow(ax, (22.2, y0 + h / 2), (25.8, y0 + h / 2))
S.arrow(ax, (47.2, y0 + h / 2), (50.8, y0 + h / 2))
S.arrow(ax, (74.2, y0 + h / 2), (77.8, y0 + h / 2))

# 下方标注
S.label(ax, 12, 18, "对应上一行与左一列\n（已重建）", fs=8.2, color=S.GRAY)
S.label(ax, 36.5, 18, "按块尺寸做平均\n得 4 或 8 个样本", fs=8.2, color=S.GRAY)
S.label(ax, 62.5, 18, "矩阵与偏置按块尺寸\n和模式索引保存于标准", fs=8.2, color=S.GRAY)
S.label(ax, 88, 18, "4×4 块保持原分辨率\n大块逐级放大到 W×H", fs=8.2, color=S.GRAY)

# 上方：维度示意
S.label(ax, 30.0, 45.5, "向量长度 4 或 8", fs=8.2, color=S.DEEP_L)
S.label(ax, 62.5, 45.5, "$A$ 与 $b$ 由训练得到，按模式索引取用", fs=8.2, color=S.GOLD)
S.label(ax, 62.5, 6.5, "低维中间结果 4×4 或 8×8，再插值到 $W\\times H$ 的亮度块",
        fs=8.2, color=S.INK)

S.save(fig, "pro", "ch11", "fig11-3.png")
