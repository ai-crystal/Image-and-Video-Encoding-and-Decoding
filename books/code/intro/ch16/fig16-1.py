# -*- coding: utf-8 -*-
"""图 16-1　码率控制的反馈环路示意。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def main() -> None:
    fig, ax = S.diagram(6.8, 3.2)

    y, h = 32, 10
    S.box(ax, 1, y, 16, h, "目标码率\nR（bit/s）", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 21, y, 18, h, "码率控制\n选 QP", fc=S.DEEP_BG, ec=S.DEEP)
    S.box(ax, 43, y, 21, h, "编码器\n预测、变换、量化", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 68, y, 16, h, "实际比特\nb[n]", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 58, 8, 26, 10, "缓冲区（漏桶）\n水位 B[n]", fc=S.GOLD_L, ec=S.GOLD)

    S.arrow(ax, (17.3, y + h / 2), (20.7, y + h / 2))
    S.arrow(ax, (39.3, y + h / 2), (42.7, y + h / 2))
    S.arrow(ax, (64.3, y + h / 2), (67.7, y + h / 2))
    S.arrow(ax, (76, y - 0.4), (76, 18.4), color=S.DEEP)
    S.label(ax, 77, 25, "每帧加入 b[n]", fs=8.0, color=S.GRAY, ha="left")

    S.arrow(ax, (66, 7.6), (66, 1.6), color=S.GOLD)
    S.label(ax, 67.5, 3.4, "按目标码率 T 匀速漏出", fs=8.0, color=S.GRAY, ha="left")

    S.line(ax, (58, 13), (30, 13), color=S.GOLD, lw=1.1)
    S.arrow(ax, (30, 13), (30, 31.6), color=S.GOLD, lw=1.1)
    S.label(ax, 33, 16.2, "水位偏差 ΔB", fs=8.0, color=S.GOLD, ha="left")
    S.label(ax, 1, 25, "水位高 → 升 QP", fs=8.0, color=S.GRAY, ha="left")
    S.label(ax, 1, 19, "水位低 → 降 QP", fs=8.0, color=S.GRAY, ha="left")

    S.label(ax, 1, 47.5, "每编一帧，实际比特回流到缓冲区，下一帧的 QP 由水位偏差决定",
            fs=8.2, color=S.INK, ha="left")

    S.save(fig, "intro", "ch16", "fig16-1.png")


if __name__ == "__main__":
    main()
