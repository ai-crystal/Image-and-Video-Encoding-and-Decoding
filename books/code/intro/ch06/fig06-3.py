# -*- coding: utf-8 -*-
"""图 6-3　AR(1) 模型下不同变换的能量集中曲线（由协方差矩阵解析计算）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S  # noqa: E402
import numpy as np  # noqa: E402

N = 8
rho = 0.95
idx = np.arange(N)
R1 = rho ** np.abs(idx[:, None] - idx[None, :])
R = np.kron(R1, R1)            # 可分离 AR(1)：行、列相关系数都是 rho


def dct_mat(n):
    C = np.zeros((n, n))
    for k in range(n):
        for i in range(n):
            ck = np.sqrt(1.0 / n) if k == 0 else np.sqrt(2.0 / n)
            C[k, i] = ck * np.cos(np.pi * (2 * i + 1) * k / (2 * n))
    return C


C = dct_mat(N)
F = np.fft.fft(np.eye(N)) / np.sqrt(N)     # 酉 DFT


def curve(T):
    A = np.kron(T, T)
    var = np.real(np.diag(A @ R @ A.conj().T))
    var = np.sort(var)[::-1]
    return np.cumsum(var) / var.sum()


c_dct = curve(C)
c_dft = curve(F)
c_id = np.cumsum(np.ones(N * N)) / (N * N)
ev = np.sort(np.linalg.eigvalsh(R))[::-1]
c_klt = np.cumsum(ev) / ev.sum()

for name, c in [("DCT", c_dct), ("KLT", c_klt), ("DFT", c_dft)]:
    print("%s: k=1 %.3f  k=4 %.3f  k=8 %.3f  k=16 %.3f" % (name, c[0], c[3], c[7], c[15]))

k = np.arange(1, N * N + 1)
fig, ax = S.canvas(6.4, 3.5)
ax.plot(k, c_klt, color=S.GOLD, lw=2.6, ls="-", label="KLT（最优正交变换）")
ax.plot(k, c_dct, color=S.DEEP, lw=1.5, ls=(0, (3, 1.8)), label="DCT-II")
ax.plot(k, c_dft, color=S.TEAL, lw=1.3, ls=(0, (6, 2, 1, 2)), label="DFT")
ax.plot(k, c_id, color=S.GRAY, lw=1.2, ls=":", label="恒等变换（不变换）")
ax.set_xlim(1, 64)
ax.set_ylim(0, 1.02)
ax.set_xticks([1, 8, 16, 32, 48, 64])
ax.set_xlabel("保留的系数个数（按方差从大到小）")
ax.set_ylabel("累计能量占比")
ax.legend(loc="lower right", frameon=True, framealpha=0.95, edgecolor=S.LGRAY)
ax.annotate("DCT 前 4 个系数占 91.6%", xy=(4, c_dct[3]), xytext=(17, 0.76),
            fontsize=9.6, color=S.DEEP,
            arrowprops=dict(arrowstyle="-", color=S.DEEP, lw=0.7))
S.save(fig, "intro", "ch06", "fig06-3.png")
