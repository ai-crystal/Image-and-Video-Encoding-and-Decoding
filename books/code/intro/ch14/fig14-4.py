# -*- coding: utf-8 -*-
"""图 14-4　音频编码标准的年份线：MP3、AAC、HE-AAC、Opus、MPEG-H 3D Audio、AV1、IAMF。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# (年份, 文本, 上下)：上下 = 1 写在轴上方，-1 写在轴下方
EVENTS = [
    (1993, "1993　MP3\nMPEG-1 Layer III", 1),
    (1997, "1997　AAC\nMPEG-2 AAC", -1),
    (2003, "2003　HE-AAC\nAAC + SBR", 1),
    (2012, "2012　Opus\nIETF RFC 6716", -1),
    (2015, "2015　MPEG-H 3D Audio\nISO/IEC 23008-3", 1),
    (2018, "2018　AV1\n免专利费的视频", -1),
    (2023, "2023　IAMF\n开放媒体联盟", 1),
]


def main() -> None:
    fig, ax = S.canvas(6.7, 2.9)
    ax.grid(False)
    ax.set_xlim(1990, 2026)
    ax.set_ylim(-1.05, 1.05)
    ax.set_yticks([])
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.set_xticks([1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025])
    ax.tick_params(axis="x", labelsize=9.5)
    ax.set_xlabel("年份", fontsize=9.5)

    ax.plot([1990, 2026], [0, 0], color=S.DEEP, lw=1.4, zorder=2)
    for yr, txt, up in EVENTS:
        ax.plot([yr, yr], [0, 0.24 * up], color=S.DEEP, lw=1.0, zorder=2)
        ax.plot([yr], [0], marker="o", ms=4.2, color=S.DEEP, zorder=3)
        ax.text(yr, 0.32 * up, txt, ha="center",
                va="bottom" if up > 0 else "top",
                fontsize=8.6, color=S.INK, linespacing=1.45)

    S.save(fig, "intro", "ch14", "fig14-4.png")


if __name__ == "__main__":
    main()
