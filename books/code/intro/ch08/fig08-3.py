# -*- coding: utf-8 -*-
"""图 8-3　算术编码的区间细分：符号 A、B、C 的概率为 0.6、0.3、0.1，消息为 BAC。

每一行把上一行选中的区间放大到整幅宽度，再按同一比例划分。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402

X0, X1 = 22.0, 92.0
SEG = [("A", 0.6), ("B", 0.3), ("C", 0.1)]
H = 6.0
ROWS = [
    # (y 中心, 选中的段序号, 右侧说明)
    (43.0, 1, ("读入 B 后", "[0.600, 0.900)")),
    (31.5, 0, ("再读 A 后", "[0.600, 0.780)")),
    (20.0, 2, ("再读 C 后", "[0.762, 0.780)")),
]
Y4 = 8.5


def main() -> None:
    fig, ax = S.diagram(6.8, 3.5, xlim=(0, 120), ylim=(0, 50))

    S.label(ax, X0, 48.9, "每一行都按同一比例划分：A 占 0.6，B 占 0.3，C 占 0.1",
            fs=8.0, ha="left", color=S.INK)

    for row, (yc, sel, note) in enumerate(ROWS):
        x = X0
        for i, (name, p) in enumerate(SEG):
            w = (X1 - X0) * p
            final = (row == 2 and i == sel)
            if final:
                fc, tc, ec = S.GOLD, "white", S.GOLD
            elif i == sel:
                fc, tc, ec = S.GOLD_L, S.INK, S.GOLD
            else:
                fc, tc, ec = S.DEEP_BG, S.GRAY, S.DEEP_L
            S.box(ax, x, yc - H / 2, w, H, "%s\n%.1f" % (name, p), fc=fc, ec=ec,
                  tc=tc, fs=7.8, rounded=0.8, lw=0.8)
            x += w
        S.label(ax, X1 + 2.0, yc + 1.5, note[0], fs=8.0, ha="left", color=S.INK)
        S.label(ax, X1 + 2.0, yc - 1.7, note[1], fs=7.6, ha="left", color=S.GRAY)

    # 放大连接线（虚线）
    def zoom(y_top, xa0, xa1, y_bot):
        S.line(ax, (xa0, y_top), (X0, y_bot), color=S.LGRAY, lw=0.8, ls="--", zorder=0)
        S.line(ax, (xa1, y_top), (X1, y_bot), color=S.LGRAY, lw=0.8, ls="--", zorder=0)

    W = X1 - X0
    zoom(43.0 - H / 2, X0 + W * 0.6, X0 + W * 0.9, 31.5 + H / 2)
    zoom(31.5 - H / 2, X0, X0 + W * 0.6, 20.0 + H / 2)
    zoom(20.0 - H / 2, X0 + W * 0.9, X1, Y4 + H / 2)

    # 最后一行：把 [0.762, 0.780) 放大，标出 49/64
    yc = Y4
    S.box(ax, X0, yc - H / 2, W, H, "最终区间  宽 0.018", fc=S.GOLD, ec=S.GOLD,
          tc="white", fs=8.0, rounded=0.8)
    S.label(ax, X1 + 2.0, yc + 1.5, "放大看", fs=8.0, ha="left", color=S.INK)
    S.label(ax, X1 + 2.0, yc - 1.7, "取 6 位小数", fs=7.6, ha="left", color=S.GRAY)
    t = (0.765625 - 0.762) / 0.018
    xp = X0 + W * t
    S.line(ax, (xp, yc - H / 2), (xp, yc - H / 2 + 2.6), color="white", lw=1.4, zorder=6)
    S.label(ax, xp, yc - H / 2 - 2.9, "0.765625 = 49/64 = 0.110001（二进制）",
            fs=7.8, ha="left", color=S.DEEP)
    S.label(ax, X0, yc - H / 2 - 2.9, "0.762", fs=7.8, ha="left", color=S.GRAY)
    S.label(ax, X1, yc - H / 2 - 2.9, "0.780", fs=7.8, ha="right", color=S.GRAY)

    S.save(fig, "intro", "ch08", "fig08-3.png")


if __name__ == "__main__":
    main()
