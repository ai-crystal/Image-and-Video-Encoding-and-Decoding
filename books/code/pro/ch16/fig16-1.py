# -*- coding: utf-8 -*-
"""图 16-1　HEVC 的 CTU→CU→PU→TU 划分（示意图）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

fig, ax = S.diagram(6.7, 3.05, ylim=(4, 46))

Y0, WH = 11.0, 26.0

# ---------- (a) CTU 四叉树 ----------
x0 = 3.0
S.rect(ax, x0, Y0, WH, WH, fc=S.DEEP_BG, ec=S.DEEP, lw=1.3, zorder=5)
# 第一层：64 -> 4 个 32
S.line(ax, (x0 + WH / 2, Y0), (x0 + WH / 2, Y0 + WH), color=S.DEEP, lw=1.1, zorder=5)
S.line(ax, (x0, Y0 + WH / 2), (x0 + WH, Y0 + WH / 2), color=S.DEEP, lw=1.1, zorder=5)
S.label(ax, x0 + 0.75 * WH, Y0 + 0.25 * WH, "32×32", fs=8.2, color=S.DEEP)
S.label(ax, x0 + 0.75 * WH, Y0 + 0.75 * WH, "32×32", fs=8.2, color=S.DEEP)
S.label(ax, x0 + 0.25 * WH, Y0 + 0.25 * WH, "32×32", fs=8.2, color=S.DEEP)
# 第二层：左上 32 -> 4 个 16
qx, qy, qs = x0, Y0 + WH / 2, WH / 2
S.line(ax, (qx + qs / 2, qy), (qx + qs / 2, qy + qs), color=S.GOLD, lw=1.1, zorder=6)
S.line(ax, (qx, qy + qs / 2), (qx + qs, qy + qs / 2), color=S.GOLD, lw=1.1, zorder=6)
S.rect(ax, qx, qy, qs, qs, fc="none", ec=S.GOLD, lw=1.0, zorder=6)
# 第三层：左上 16 -> 4 个 8
tx, ty, ts = qx, qy + qs / 2, qs / 2
S.line(ax, (tx + ts / 2, ty), (tx + ts / 2, ty + ts), color=S.TEAL, lw=1.0, zorder=7)
S.line(ax, (tx, ty + ts / 2), (tx + ts, ty + ts / 2), color=S.TEAL, lw=1.0, zorder=7)
S.rect(ax, tx, ty, ts, ts, fc="none", ec=S.TEAL, lw=1.0, zorder=7)
S.label(ax, x0 + 0.5 * WH, 42.6, "(a) CTU 的四叉树", fs=8.8, color=S.INK)

# ---------- (b) 一个 32×32 CU 的 PU ----------
xb = 37.0
S.rect(ax, xb, Y0, WH, WH, fc=S.DEEP_BG, ec=S.DEEP, lw=1.3, zorder=5)
S.line(ax, (xb, Y0 + WH / 2), (xb + WH, Y0 + WH / 2), color=S.DEEP, lw=1.1, zorder=5)
S.label(ax, xb + WH / 2, Y0 + 0.75 * WH, "32×16", fs=8.8, color=S.DEEP)
S.label(ax, xb + WH / 2, Y0 + 0.25 * WH, "32×16", fs=8.8, color=S.DEEP)
S.label(ax, xb + 0.5 * WH, 42.6, "(b) 同一 CU 的 PU 划分", fs=8.8, color=S.INK)
S.label(ax, xb + 0.5 * WH, 7.2, "2N×N", fs=8.4, color=S.GRAY)

# ---------- (c) TU 的四叉树 ----------
xc = 71.0
S.rect(ax, xc, Y0, WH, WH, fc=S.DEEP_BG, ec=S.DEEP, lw=1.3, zorder=5)
S.line(ax, (xc + WH / 2, Y0), (xc + WH / 2, Y0 + WH), color=S.DEEP, lw=1.1, zorder=5)
S.line(ax, (xc, Y0 + WH / 2), (xc + WH, Y0 + WH / 2), color=S.DEEP, lw=1.1, zorder=5)
# 左上 16×16 -> 4 个 8×8
ux, uy, us = xc, Y0 + WH / 2, WH / 2
S.line(ax, (ux + us / 2, uy), (ux + us / 2, uy + us), color=S.GOLD, lw=1.1, zorder=6)
S.line(ax, (ux, uy + us / 2), (ux + us, uy + us / 2), color=S.GOLD, lw=1.1, zorder=6)
S.rect(ax, ux, uy, us, us, fc=S.GOLD_L, ec=S.GOLD, lw=1.0, zorder=6)
S.label(ax, xc + 0.75 * WH, Y0 + 0.75 * WH, "16×16", fs=8.2, color=S.DEEP)
S.label(ax, xc + 0.75 * WH, Y0 + 0.25 * WH, "16×16", fs=8.2, color=S.DEEP)
S.label(ax, xc + 0.25 * WH, Y0 + 0.25 * WH, "16×16", fs=8.2, color=S.DEEP)
S.label(ax, xc + 0.5 * WH, 42.6, "(c) 同一 CU 的 TU 划分", fs=8.8, color=S.INK)

# 底部说明
S.label(ax, 50.0, 4.2, "深蓝线为 32×32 划分，赭金线为 16×16，青绿线为 8×8", fs=8.2, color=S.GRAY)

S.save(fig, "pro", "ch16", "fig16-1.png")
