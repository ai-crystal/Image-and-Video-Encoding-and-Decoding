# -*- coding: utf-8 -*-
"""图 15-1　码流层级与 NAL 单元排列示意。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S


def main() -> None:
    fig, ax = S.diagram(6.8, 3.7)

    S.label(ax, 1, 47.5,
            "包含关系：序列由若干图像组成，图像由若干片组成，片由若干宏块或 CTU 组成",
            fs=8.2, ha="left")

    # 上排：四级层级
    boxes = [
        (1, 21, "序列\nSPS、PPS"),
        (27, 21, "图像（帧）\n帧头、参考列表"),
        (53, 21, "片 slice\n片头、块数据"),
        (79, 20, "宏块 / CTU\n预测模式与残差"),
    ]
    for x, w, txt in boxes:
        S.box(ax, x, 31, w, 12, txt, fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.4)
    for x0, x1 in [(22, 27), (48, 53), (74, 79)]:
        S.arrow(ax, (x0 + 0.4, 37), (x1 - 0.4, 37), color=S.DEEP, lw=1.0)
    S.label(ax, 24.5, 40.6, "包含", fs=8.0, color=S.GRAY)
    S.label(ax, 50.5, 40.6, "包含", fs=8.0, color=S.GRAY)
    S.label(ax, 76.5, 40.6, "包含", fs=8.0, color=S.GRAY)

    # 下排：Annex B 字节流里的 NAL 单元
    S.label(ax, 1, 22.5, "传送时（Annex B 字节流）：每个 NAL 单元前加起始码",
            fs=8.2, ha="left")
    y, h = 9.0, 10.5
    units = [(7, 13, "SPS\n类型 7"), (28, 13, "PPS\n类型 8"),
             (49, 21, "IDR 片\n类型 5"), (78, 21, "P 片\n类型 1")]
    codes = [(1, 6), (22, 6), (43, 6), (72, 6)]
    for x, w in codes:
        S.rect(ax, x, y, w, h, fc=S.DEEP, ec=S.DEEP, lw=0.8)
    for x, w, txt in units:
        S.box(ax, x, y, w, h, txt, fc=S.BG, ec=S.DEEP_L, fs=8.4)
    S.label(ax, 1, 5.6, "起始码 00 00 01（或 00 00 00 01）", fs=8.0, color=S.GRAY, ha="left")

    S.label(ax, 1, 0.6,
            "文件封装里不用起始码，改用 4 字节长度前缀，参数集存进 avcC",
            fs=8.0, color=S.GRAY, ha="left")

    S.save(fig, "intro", "ch15", "fig15-1.png")


if __name__ == "__main__":
    main()
