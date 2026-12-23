# -*- coding: utf-8 -*-
"""图 10-1　块匹配：搜索窗口、候选位置与运动矢量。

灰点是候选位置（示意图，只画了每隔 4 像素的位置），金色方块是 SAD 最小的匹配块，
箭头是从同位置指向最佳匹配的运动矢量。像素到画布坐标按 1.1 单位/像素换算。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

PX = 1.1
CX, CY = 50.0, 23.0
BLK = 16 * PX


def main() -> None:
    fig, ax = S.diagram(6.8, 3.4, xlim=(0, 100), ylim=(0, 50))

    # 参考帧区域
    S.rect(ax, 8, 2, 84, 46, fc=S.BG, ec=S.LGRAY, lw=0.8)
    S.label(ax, 10.5, 45.2, "参考帧（已解码）", fs=8.2, ha="left", color=S.GRAY)

    # 搜索窗口 ±16 像素
    hw = 16 * PX
    S.rect(ax, CX - hw, CY - hw, 2 * hw, 2 * hw, fc="none", ec=S.DEEP_L, lw=0.9, ls="--")
    S.label(ax, CX, CY + hw + 1.8, "搜索窗口（±16 像素）", fs=8.2, color=S.DEEP)

    # 候选位置：每隔 4 像素一个点
    for dx in range(-16, 17, 4):
        for dy in range(-16, 17, 4):
            ax.plot([CX + dx * PX], [CY + dy * PX], marker="o", ms=1.6,
                    color=S.GRAY, zorder=2)

    # 同位置
    ax.plot([CX], [CY], marker="+", ms=7, mew=1.3, color=S.DEEP, zorder=5)
    S.label(ax, CX - 1.8, CY + 2.4, "同位置", fs=8.2, color=S.DEEP, ha="right")

    # 最佳匹配块：偏移 (6, -7) 像素
    bx, by = CX + 7 * PX, CY - 7 * PX
    S.box(ax, bx - BLK / 2, by - BLK / 2, BLK, BLK, "", fc=S.GOLD_L, ec=S.GOLD,
          lw=1.0, rounded=0.6, zorder=3)
    S.arrow(ax, (CX, CY), (bx, by), color=S.DEEP, lw=1.3, mutation=10, zorder=6)
    S.label(ax, CX - 2.0, CY - 3.5, "运动矢量", fs=8.2, color=S.INK, ha="right")
    S.label(ax, bx, by - 5.4, "最佳匹配块", fs=8.2, color=S.INK, ha="center")

    S.save(fig, "intro", "ch10", "fig10-1.png")


if __name__ == "__main__":
    main()
