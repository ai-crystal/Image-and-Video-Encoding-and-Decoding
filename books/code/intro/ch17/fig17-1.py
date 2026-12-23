# -*- coding: utf-8 -*-
"""图 17-1　端到端神经图像压缩框图（含尺度超先验）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def main() -> None:
    fig, ax = S.diagram(6.8, 4.5)

    # 编码端主支路
    S.label(ax, 8, 43, "x", fs=9.0)
    S.box(ax, 14, 38, 15, 10, "g_a\n分析变换", fc=S.DEEP_BG, ec=S.DEEP)
    S.box(ax, 32, 38, 8, 10, "Q\n量化", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 43, 38, 14, 10, "熵编码\n(算术)", fc=S.BG, ec=S.DEEP_L)
    S.arrow(ax, (9.2, 43), (13.6, 43))
    S.arrow(ax, (29.3, 43), (31.7, 43))
    S.arrow(ax, (40.3, 43), (42.7, 43))
    S.label(ax, 41.3, 45.4, r"$\hat{y}$", fs=8.4, color=S.GRAY)

    # 超先验支路（编码）
    S.box(ax, 12, 20, 14, 10, "h_a\n超先验编码", fc=S.DEEP_BG, ec=S.DEEP)
    S.box(ax, 29, 20, 8, 10, "Q\n量化", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 40, 20, 14, 10, "熵编码", fc=S.BG, ec=S.DEEP_L)
    S.arrow(ax, (19, 37.7), (19, 30.3))
    S.label(ax, 20.3, 34, "y", fs=8.4, color=S.GRAY)
    S.arrow(ax, (26.3, 25), (28.7, 25))
    S.arrow(ax, (37.3, 25), (39.7, 25))
    S.label(ax, 38.3, 27.4, r"$\hat{z}$", fs=8.4, color=S.GRAY)
    S.label(ax, 1, 32.2, "超先验支路", fs=8.2, color=S.GRAY, ha="left")

    # 码流
    S.box(ax, 58, 20, 14, 20, "码流\n" r"$\hat{y}$ 的比特" "\n" r"+ $\hat{z}$ 的比特",
          fc=S.GOLD_L, ec=S.GOLD)
    S.arrow(ax, (57.3, 41), (62, 40.3))
    S.arrow(ax, (54.3, 25), (57.7, 25))

    # 超先验支路（解码）
    S.box(ax, 76, 31, 13, 10, "熵解码", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 76, 18, 13, 10, "h_s\n超先验解码", fc=S.DEEP_BG, ec=S.DEEP)
    S.arrow(ax, (72.3, 36), (75.7, 36))
    S.arrow(ax, (82.5, 30.7), (82.5, 28.3))

    # 解码端主支路
    S.box(ax, 58, 2, 14, 10, "熵解码", fc=S.BG, ec=S.DEEP_L)
    S.box(ax, 34, 2, 15, 10, "g_s\n合成变换", fc=S.DEEP_BG, ec=S.DEEP)
    S.arrow(ax, (65, 19.7), (65, 12.3))
    S.arrow(ax, (57.7, 7), (49.3, 7))
    S.line(ax, (82.5, 17.7), (82.5, 7), color=S.TEAL, lw=1.0)
    S.arrow(ax, (82.5, 7), (72.3, 7), color=S.TEAL, lw=1.0)
    S.label(ax, 84, 14.5, "σ", fs=8.6, color=S.TEAL)
    S.label(ax, 18, 7, r"重建 $\hat{x}$", fs=8.8)

    S.label(ax, 1, 49.2, "编码端", fs=8.2, color=S.GRAY, ha="left")
    S.label(ax, 1, 14.2, "解码端", fs=8.2, color=S.GRAY, ha="left")

    S.save(fig, "intro", "ch17", "fig17-1.png")


if __name__ == "__main__":
    main()
