# -*- coding: utf-8 -*-
"""图 17-4　神经音频编码器的残差矢量量化（RVQ）结构框图。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def main() -> None:
    fig, ax = S.diagram(6.8, 4.2)

    S.label(ax, 1, 48.0, "编码端", fs=8.2, color=S.GRAY, ha="left")
    S.label(ax, 57, 48.0, "解码端", fs=8.2, color=S.GRAY, ha="left")

    # 输入与编码器
    S.label(ax, 3.4, 42.5, "输入\n波形", fs=8.6)
    S.box(ax, 9, 38, 18, 9, "编码器\n卷积网络", fc=S.DEEP_BG, ec=S.DEEP)
    S.arrow(ax, (5.8, 42.5), (8.7, 42.5))
    S.arrow(ax, (18, 37.7), (18, 34.3))
    S.label(ax, 19.4, 36.0, "z", fs=8.6, color=S.GRAY, ha="left")

    # RVQ 各级：先量化，再把残差交给下一级
    stages = [(27.0, "第 1 级\n码本 1024"), (17.0, "第 2 级\n码本 1024"),
              (3.0, "第 Q 级\n码本 1024")]
    for y, txt in stages:
        S.box(ax, 9, y, 18, 7, txt, fc=S.GOLD_L, ec=S.GOLD)
    S.arrow(ax, (18, 26.7), (18, 24.3))
    S.label(ax, 19.4, 25.5, "残差", fs=8.4, color=S.GRAY, ha="left")
    S.arrow(ax, (18, 16.7), (18, 15.2))
    S.label(ax, 18, 14.2, r"$\vdots$", fs=10.0, color=S.GRAY)
    S.arrow(ax, (18, 13.1), (18, 10.3))
    S.label(ax, 19.4, 11.6, "残差", fs=8.4, color=S.GRAY, ha="left")

    # 码流：各级索引
    S.box(ax, 36, 4, 16, 30, "码流\n各级索引\n（算术编码）", fc=S.DEEP_BG, ec=S.DEEP)
    for y in (30.5, 20.5, 6.5):
        S.arrow(ax, (27.3, y), (35.7, y), color=S.GOLD, lw=0.9, ls="--")

    # 解码端：查表取各级码本向量相加，再送解码器
    S.box(ax, 57, 16, 15, 12, "查表\n向量相加", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 77, 16, 13, 12, "解码器\n卷积网络", fc=S.DEEP_BG, ec=S.DEEP)
    S.arrow(ax, (52.2, 22), (56.6, 22), shrinkA=0, shrinkB=0)
    S.arrow(ax, (72.4, 22), (76.6, 22), shrinkA=0, shrinkB=0)
    S.arrow(ax, (90.4, 22), (94.2, 22), shrinkA=0, shrinkB=0)
    S.label(ax, 94.8, 22, "输出", fs=8.6, ha="left")
    S.label(ax, 57, 8.4, "每级索引 10 bit，Q 级共 10Q bit 一帧",
            fs=8.2, color=S.GRAY, ha="left")

    S.save(fig, "intro", "ch17", "fig17-4.png")


if __name__ == "__main__":
    main()
