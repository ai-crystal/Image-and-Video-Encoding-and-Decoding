# -*- coding: utf-8 -*-
"""图 4-2 二元信源：熵、分块霍夫曼的平均码长（由公式与霍夫曼算法计算）。"""
import sys
import heapq
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import numpy as np

S.setup()
import matplotlib.pyplot as plt


def entropy(p):
    p = np.asarray(p, float)
    return -(p * np.log2(p) + (1 - p) * np.log2(1 - p))


def huffman_lengths(probs):
    """返回每个符号的码长（经典霍夫曼合并）。"""
    n = len(probs)
    if n == 1:
        return np.zeros(1)
    heap = [(float(probs[i]), [i]) for i in range(n)]
    heapq.heapify(heap)
    lens = np.zeros(n)
    while len(heap) > 1:
        pa, ia = heapq.heappop(heap)
        pb, ib = heapq.heappop(heap)
        for i in ia + ib:
            lens[i] += 1
        heapq.heappush(heap, (pa + pb, ia + ib))
    return lens


def block_huffman(p, n):
    """把 n 个二元符号看成一块，按二项分布列出 2^n 个块的码字并求平均码长（bit/符号）。"""
    probs = []
    for k in range(n + 1):
        pr = comb(n, k) * p ** k * (1 - p) ** (n - k)
        probs += [pr / comb(n, k)] * comb(n, k)   # 同一 k 的不同排列概率相同
    probs = np.array(probs)
    lens = huffman_lengths(probs)
    return float(np.dot(probs, lens) / n)


ps = np.linspace(0.004, 0.5, 200)
h = entropy(ps)
blocks = {n: np.array([block_huffman(p, n) for p in ps]) for n in (1, 2, 4, 8)}

fig, ax = S.canvas(6.5, 3.5)
ax.plot(ps, h, color=S.DEEP, lw=2.0, label="熵 H(p)", zorder=5)
ax.plot(ps, blocks[1], color=S.GOLD, lw=1.2, label="霍夫曼，块长 1")
ax.plot(ps, blocks[2], color=S.TEAL, lw=1.2, ls="--", label="霍夫曼，块长 2")
ax.plot(ps, blocks[4], color=S.PLUM, lw=1.2, ls="-.", label="霍夫曼，块长 4")
ax.plot(ps, blocks[8], color=S.GREEN, lw=1.2, ls=":", label="霍夫曼，块长 8")
ax.axvline(0.1, color=S.GRAY, lw=0.7, ls=(0, (3, 3)), zorder=1)
ax.text(0.103, 1.05, "p = 0.1", fontsize=9, color=S.GRAY, ha="left", va="center")
ax.set_xlim(0, 0.5)
ax.set_ylim(0, 1.14)
ax.set_xlabel("符号 1 出现的概率 p")
ax.set_ylabel("每符号平均码长（bit）")
ax.legend(loc="center right", bbox_to_anchor=(1.0, 0.52), frameon=False, fontsize=9.2,
          handlelength=1.8)
S.save(fig, "pro", "ch04", "fig04-1.png")
