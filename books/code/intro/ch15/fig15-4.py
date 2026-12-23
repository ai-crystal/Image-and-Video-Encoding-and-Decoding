# -*- coding: utf-8 -*-
"""图 15-4　AAC 的 ADTS 帧头字段划分（56 位 = 7 字节，保护位为 0 时再加 2 字节 CRC）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

FIELDS = [
    ("同步字", 12, "= 0xFFF"),
    ("版本 ID", 1, ""),
    ("层", 2, "= 00"),
    ("保护位", 1, ""),
    ("档次", 2, ""),
    ("采样率索引", 4, "如 3 为 48 kHz"),
    ("私有位", 1, ""),
    ("声道配置", 3, ""),
    ("原始/家用", 2, ""),
    ("版权", 2, ""),
    ("帧长", 13, "含帧头"),
    ("缓冲区满度", 11, ""),
    ("块个数", 2, ""),
]


def main() -> None:
    fig, ax = S.diagram(6.8, 4.15)

    S.label(ax, 4, 47.8, "ADTS 帧头：56 位，即 7 字节", fs=8.6, ha="left", weight="bold")
    S.label(ax, 4, 43.4, "13 位帧长字段最大 8191 字节；保护位为 0 时帧头后面再接 2 字节 CRC，共 9 字节",
            fs=8.0, color=S.GRAY, ha="left")

    x0, total_w, bits = 4.0, 92.0, 56
    ub = total_w / bits
    y, h = 32.0, 7.5
    x = x0
    for i, (name, nb, _) in enumerate(FIELDS):
        w = nb * ub
        fc = S.DEEP_BG if i % 2 == 0 else S.GOLD_L
        ec = S.DEEP if i % 2 == 0 else S.GOLD
        S.rect(ax, x, y, w, h, fc=fc, ec=ec, lw=0.8)
        x += w

    # 位序号刻度
    acc = 0
    marks = [0]
    for _, nb, _ in FIELDS:
        acc += nb
        marks.append(acc)
    for b in [0, 12, 16, 22, 30, 43, 56]:
        S.label(ax, x0 + b * ub, y - 2.6, str(b), fs=7.6, color=S.GRAY)

    # 图例：字段名、位宽、说明
    for i, (name, nb, val) in enumerate(FIELDS):
        col, row = i % 2, i // 2
        lx = 4 + col * 47
        ly = 22.8 - row * 2.95
        fc = S.DEEP_BG if i % 2 == 0 else S.GOLD_L
        ec = S.DEEP if i % 2 == 0 else S.GOLD
        S.rect(ax, lx, ly - 0.9, 2.2, 1.8, fc=fc, ec=ec, lw=0.6)
        txt = "%s %d 位" % (name, nb)
        if val:
            txt += " " + val
        S.label(ax, lx + 3.2, ly, txt, fs=8.0, ha="left")

    S.save(fig, "intro", "ch15", "fig15-4.png")


if __name__ == "__main__":
    main()
