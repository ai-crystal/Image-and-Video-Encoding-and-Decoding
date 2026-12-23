# -*- coding: utf-8 -*-
"""图 15-2　MPEG-TS 包的字段划分（188 字节 = 4 字节包头 + 184 字节载荷）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

FIELDS = [
    ("同步字节", 8, "= 0x47"),
    ("传输错误指示", 1, ""),
    ("载荷单元起始指示", 1, ""),
    ("传输优先级", 1, ""),
    ("包标识 PID", 13, ""),
    ("加扰控制", 2, ""),
    ("自适应字段控制", 2, ""),
    ("连续计数器", 4, ""),
]


def main() -> None:
    fig, ax = S.diagram(6.8, 4.5)

    # 第一行：整个包
    S.label(ax, 4, 47.5, "188 字节的固定长度包", fs=8.6, ha="left", weight="bold")
    S.box(ax, 4, 37, 4, 7, "", fc=S.DEEP, ec=S.DEEP)
    S.box(ax, 8, 37, 88, 7, "载荷 184 字节", fc=S.BG, ec=S.DEEP_L, fs=8.4)
    S.arrow(ax, (29, 45.4), (7.6, 44.3), color=S.GRAY, lw=0.7, mutation=7)
    S.label(ax, 30, 46.0, "包头 4 字节", fs=8.0, color=S.GRAY, ha="left")
    S.label(ax, 4, 32.4, "188 = 4 + 184，每包以同步字节 0x47 开头，连续收到几个 0x47 即重新同步",
            fs=8.0, color=S.GRAY, ha="left")

    # 第二行：包头放大到 32 位
    S.label(ax, 4, 27.6, "包头放大到 32 位", fs=8.6, ha="left", weight="bold")
    x0, total_w, bits = 4.0, 92.0, 32
    ub = total_w / bits
    y, h = 17.5, 7.5
    palette = [S.DEEP_BG, S.GOLD_L, S.GOLD_L, S.GOLD_L, S.DEEP_BG,
               S.GOLD_L, S.GOLD_L, S.DEEP_BG]
    edges = [S.DEEP, S.GOLD, S.GOLD, S.GOLD, S.DEEP, S.GOLD, S.GOLD, S.DEEP]
    x = x0
    for i, (name, nb, _) in enumerate(FIELDS):
        w = nb * ub
        S.rect(ax, x, y, w, h, fc=palette[i], ec=edges[i], lw=0.8)
        x += w
    for b in [0, 8, 11, 24, 26, 28, 32]:
        S.label(ax, x0 + b * ub, y - 2.8, str(b), fs=8.0, color=S.GRAY)

    # 图例：字段名、位宽、取值
    for i, (name, nb, val) in enumerate(FIELDS):
        col, row = i % 2, i // 2
        lx = 4 + col * 47
        ly = 9.4 - row * 3.0
        S.rect(ax, lx, ly - 1.0, 2.2, 2.0, fc=palette[i], ec=edges[i], lw=0.6)
        txt = "%s %d 位" % (name, nb)
        if val:
            txt += " " + val
        S.label(ax, lx + 3.2, ly, txt, fs=8.0, ha="left")

    S.save(fig, "intro", "ch15", "fig15-2.png")


if __name__ == "__main__":
    main()
