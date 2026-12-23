# -*- coding: utf-8 -*-
"""图 14-2　两条标准路线：ITU-T/ISO 的 H.26x 与 Google/AOMedia 的 VPx、AV1。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.8, 3.2)


def x_of(year):
    return 8.0 + (year - 2003) * 4.4


W, H = 13.0, 10.0

# 上道：H.264 -> HEVC -> VVC
S.arrow(ax, (3.0, 27.0), (96.0, 27.0), color=S.DEEP, lw=1.0, mutation=11)
for year, name, fc, ec in [(2003, "H.264", S.DEEP_BG, S.DEEP),
                           (2013, "HEVC", S.DEEP_BG, S.DEEP),
                           (2020, "VVC", S.DEEP_BG, S.DEEP)]:
    x = x_of(year)
    S.box(ax, x - W / 2, 32.0, W, H, "%s\n%d" % (name, year), fc=fc, ec=ec,
          tc=S.INK, fs=8.6)
    S.arrow(ax, (x, 32.0), (x, 27.0), color=S.DEEP, lw=0.8, shrinkB=0.0)
for y0, y1 in [(2003, 2013), (2013, 2020)]:
    S.arrow(ax, (x_of(y0) + W / 2 + 0.4, 37.0), (x_of(y1) - W / 2 - 0.4, 37.0),
            color=S.GRAY, lw=0.7, ls=(0, (3, 2)))

# 下道：VP8 -> VP9 -> AV1
S.arrow(ax, (3.0, 7.0), (96.0, 7.0), color=S.GOLD, lw=1.0, mutation=11)
for year, name in [(2010, "VP8"), (2013, "VP9"), (2018, "AV1")]:
    x = x_of(year)
    S.box(ax, x - W / 2, 12.0, W, H, "%s\n%d" % (name, year), fc=S.GOLD_L, ec=S.GOLD,
          tc=S.INK, fs=8.6)
    S.arrow(ax, (x, 12.0), (x, 7.0), color=S.GOLD, lw=0.8, shrinkB=0.0)
for y0, y1 in [(2010, 2013), (2013, 2018)]:
    S.arrow(ax, (x_of(y0) + 5.8 + 0.6, 17.0), (x_of(y1) - 5.8 - 0.6, 17.0),
            color=S.GRAY, lw=0.7, ls=(0, (3, 2)))

S.label(ax, 3.0, 46.0, "ITU-T 与 ISO/IEC：H.26x 系列，主要靠专利池授权", fs=8.6,
        color=S.DEEP, ha="left")
S.label(ax, 3.0, 3.0, "Google 与开放媒体联盟：VPx 与 AV1（免专利费）", fs=8.6,
        color=S.GOLD, ha="left")
S.save(fig, "intro", "ch14", "fig14-2.png")
