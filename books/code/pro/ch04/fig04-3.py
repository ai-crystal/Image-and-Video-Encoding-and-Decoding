# -*- coding: utf-8 -*-
"""图 4-3 rANS 的编码与解码流程：互逆的状态更新与重归一化。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def main():
    fig, ax = S.diagram(6.6, 4.0, xlim=(0, 100), ylim=(0, 58))

    # ---------------- 编码行 ----------------
    S.label(ax, 2, 56.2, "编码：按逆序处理符号（从最后一个到第一个）", fs=8.4, color=S.DEEP,
            ha="left", weight="bold")
    S.box(ax, 2, 42, 16, 12, "状态 $x$", fc=S.DEEP_BG)
    S.box(ax, 24, 42, 30, 12,
          "$x' = \\lfloor x/f_s \\rfloor \\cdot M$\n$+ (x\\ \\mathrm{mod}\\ f_s) + C_s$",
          fc=S.BG)
    S.box(ax, 60, 42, 24, 12,
          "若 $x' \\geq bL$：\n输出低字节\n$x' \\leftarrow \\lfloor x'/b \\rfloor$", fc=S.BG)
    S.box(ax, 88, 42, 11, 12, "码流\n（逆序）", fc=S.GOLD_L, ec=S.GOLD)
    S.arrow(ax, (18, 48), (24, 48))
    S.arrow(ax, (54, 48), (60, 48))
    S.arrow(ax, (84, 48), (88, 48))
    # 状态送回
    S.line(ax, (72, 42), (72, 38.0), color=S.DEEP, lw=0.9)
    S.line(ax, (72, 38.0), (10, 38.0), color=S.DEEP, lw=0.9)
    S.arrow(ax, (10, 38.0), (10, 42), lw=0.9)
    S.label(ax, 41, 35.2, "状态 $x'$ 送回，作为下一个（更靠前的）符号的 $x$", fs=8.0, color=S.DEEP)

    # ---------------- 解码行 ----------------
    S.label(ax, 2, 31.2, "解码：按正序恢复符号（从第一个到最后一个）", fs=8.4, color=S.DEEP,
            ha="left", weight="bold")
    S.box(ax, 2, 17, 16, 12, "状态 $x$", fc=S.DEEP_BG)
    S.box(ax, 24, 17, 30, 12,
          "$r = x\\ \\mathrm{mod}\\ M$\n$r \\in [C_s,\\, C_s+f_s) \\rightarrow s$", fc=S.BG)
    S.box(ax, 60, 17, 24, 12,
          "$x \\leftarrow f_s \\lfloor x/M \\rfloor$\n$+ (x\\ \\mathrm{mod}\\ M) - C_s$", fc=S.BG)
    S.box(ax, 88, 17, 11, 12, "符号 $s$", fc=S.GOLD_L, ec=S.GOLD)
    S.arrow(ax, (18, 23), (24, 23))
    S.arrow(ax, (54, 23), (60, 23))
    S.arrow(ax, (84, 23), (88, 23))
    # 状态送回（先读入字节）
    S.line(ax, (72, 17), (72, 13.0), color=S.DEEP, lw=0.9)
    S.line(ax, (72, 13.0), (10, 13.0), color=S.DEEP, lw=0.9)
    S.arrow(ax, (10, 13.0), (10, 17), lw=0.9)
    S.label(ax, 41, 10.2, "若 $x < L$，先读入一个字节：$x \\leftarrow b\\,x + \\mathrm{byte}$，再送回",
            fs=8.0, color=S.DEEP)

    S.label(ax, 50, 4.4,
            "$M$：总频率　$b$：基数（通常取 256）　$L$：状态下界　状态始终落在 $[L,\\, bL)$ 内",
            fs=8.0, color=S.GRAY)
    S.save(fig, "pro", "ch04", "fig04-3.png")


main()
