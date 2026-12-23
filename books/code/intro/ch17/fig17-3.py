# -*- coding: utf-8 -*-
"""图 17-3　传统混合编码器与学习型编码器的结构对照示意。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

LEFT = [
    "预测：帧内方向、帧间运动补偿",
    "变换：DCT、DST 与可变块",
    "量化：QP 与量化矩阵",
    "熵编码：CABAC / CAVLC",
]
RIGHT = [
    "分析变换 g_a：卷积与 GDN",
    "量化：加性噪声代替取整",
    "熵模型：超先验与上下文",
    "算术编码：按学到的概率",
]


def main() -> None:
    fig, ax = S.diagram(6.8, 3.9)
    xs = [(8, "传统混合编码器", LEFT, S.DEEP_BG, S.DEEP),
          (58, "学习型编码器", RIGHT, S.GOLD_L, S.GOLD)]
    for x0, title, items, fc, ec in xs:
        cx = x0 + 17
        S.label(ax, cx, 48.6, title, fs=9.2, weight="bold")
        for k, txt in enumerate(items):
            y = 35 - k * 10
            S.box(ax, x0, y, 34, 7, txt, fc=fc, ec=ec, fs=8.2)
            if k < 3:
                S.arrow(ax, (cx, y - 0.2), (cx, y - 2.6), color=ec, lw=1.0)
    S.label(ax, 25, 1.0, "模块由人设计，参数写进标准", fs=8.0, color=S.GRAY)
    S.label(ax, 75, 1.0, "网络与熵模型由数据训练，损失为 R + λD",
            fs=8.0, color=S.GRAY)
    S.save(fig, "intro", "ch17", "fig17-3.png")


if __name__ == "__main__":
    main()
