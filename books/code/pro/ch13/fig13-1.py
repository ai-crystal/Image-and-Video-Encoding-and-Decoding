# -*- coding: utf-8 -*-
"""图 13-3  五种二值化对 v = 0、1、2、5 的码字：一元、截断一元、0 阶与 1 阶指数哥伦布、定长。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import figstyle as S


def unary(v):
    return "1" * v + "0"


def trunc_unary(v, cmax=7):
    return "1" * v if v >= cmax else "1" * v + "0"


def eg(v, k=0):
    q, r = v >> k, v & ((1 << k) - 1)
    b = bin(q + 1)[2:]
    return "0" * (len(b) - 1) + b + (bin(r)[2:].zfill(k) if k else "")


def fixed(v, n=3):
    return bin(v)[2:].zfill(n)


SCHEMES = [
    ("一元码", unary),
    ("截断一元", trunc_unary),
    ("0 阶指数", lambda v: eg(v, 0)),
    ("1 阶指数", lambda v: eg(v, 1)),
    ("定长 3 位", lambda v: fixed(v, 3)),
]

vals = [0, 1, 2, 5]
CELL = 1.35
GAP = 1.25
LEFT = 8.0
ROW = 2.05
MAXB = 6

for nm, fn in SCHEMES:
    print(nm, [fn(v) for v in vals])

S.setup()
fig, ax = plt.subplots(figsize=(6.9, 1.95))
fig.subplots_adjust(left=0.005, right=0.995, top=0.99, bottom=0.01)

rows = len(SCHEMES)
for ri, (nm, fn) in enumerate(SCHEMES):
    y = (rows - 1 - ri) * ROW
    ax.text(LEFT - 0.6, y + CELL / 2, nm, ha="right", va="center", fontsize=8.2, color=S.INK)
    for vi, v in enumerate(vals):
        code = fn(v)
        x0 = LEFT + vi * (MAXB * CELL + GAP)
        for k, ch in enumerate(code):
            ax.add_patch(Rectangle((x0 + k * CELL, y), CELL, CELL,
                                   facecolor=S.DEEP_BG if ch == "1" else "white",
                                   edgecolor=S.GRAY, lw=0.6))
            ax.text(x0 + (k + 0.5) * CELL, y + CELL / 2, ch, ha="center", va="center",
                    fontsize=8.0, color=S.INK if ch == "0" else S.DEEP)

ytop = (rows - 1) * ROW + CELL + 0.10
for vi, v in enumerate(vals):
    x0 = LEFT + vi * (MAXB * CELL + GAP)
    ax.text(x0 + MAXB * CELL / 2, ytop + 0.05, "$v=%d$" % v, ha="center", va="bottom",
            fontsize=8.4, color=S.GRAY)

ax.set_xlim(0, LEFT + len(vals) * (MAXB * CELL + GAP) - GAP + 0.15)
ax.set_ylim(-0.25, ytop + 0.85)
ax.set_aspect("equal")
ax.axis("off")

S.save(fig, "pro", "ch13", "fig13-1.png")
