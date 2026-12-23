# -*- coding: utf-8 -*-
"""图 10-3　I/P/B 帧的预测关系、显示顺序与解码顺序。

上排是显示顺序 I₀、B₁、P₂；箭头表示预测时的参考关系，蓝色是前向（参考过去已显示的帧），
金色是后向（参考之后才显示的帧）。下排是把这三帧解码出来的先后顺序。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

BW, BH = 18.0, 8.0
XS = [18.0, 46.0, 74.0]
YA, YB = 30.0, 12.0


def main() -> None:
    fig, ax = S.diagram(6.8, 3.2, xlim=(0, 100), ylim=(0, 47))

    # 显示顺序
    S.label(ax, 2, YA + BH / 2, "显示顺序", fs=8.6, ha="left", color=S.DEEP, weight="bold")
    for x, name in zip(XS, ["$I_0$", "$B_1$", "$P_2$"]):
        S.box(ax, x, YA, BW, BH, name, fc=S.DEEP_BG, ec=S.DEEP_L, fs=9.2)

    # 参考关系（弧线画在方框上方）
    S.arrow(ax, (XS[0] + 6, YA + BH), (XS[1] + 6, YA + BH), color=S.DEEP, rad=-0.35, lw=1.1)
    S.arrow(ax, (XS[0] + 12, YA + BH), (XS[2] + 15, YA + BH), color=S.DEEP, rad=-0.22, lw=1.1)
    S.arrow(ax, (XS[2] + 8, YA + BH), (XS[1] + 12, YA + BH), color=S.GOLD, rad=0.32, lw=1.1)

    # 解码顺序
    S.label(ax, 2, YB + BH / 2, "解码顺序", fs=8.6, ha="left", color=S.DEEP, weight="bold")
    for x, name in zip(XS, ["$I_0$", "$P_2$", "$B_1$"]):
        S.box(ax, x, YB, BW, BH, name, fc=S.BG, ec=S.DEEP_L, fs=9.2)
    S.arrow(ax, (XS[0] + BW, YB + BH / 2), (XS[1], YB + BH / 2), color=S.GRAY, lw=0.9)
    S.arrow(ax, (XS[1] + BW, YB + BH / 2), (XS[2], YB + BH / 2), color=S.GRAY, lw=0.9)

    # 图例
    S.line(ax, (2, 3.4), (6, 3.4), color=S.DEEP, lw=1.2)
    S.label(ax, 6.8, 3.4, "前向预测（参考过去帧）", fs=8.2, ha="left", color=S.INK)
    S.line(ax, (48, 3.4), (52, 3.4), color=S.GOLD, lw=1.2)
    S.label(ax, 52.8, 3.4, "后向预测（参考未来帧）", fs=8.2, ha="left", color=S.INK)

    S.save(fig, "intro", "ch10", "fig10-3.png")


if __name__ == "__main__":
    main()
