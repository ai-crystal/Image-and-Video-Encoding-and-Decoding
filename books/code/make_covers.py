# -*- coding: utf-8 -*-
"""从 E:/Study/0-logo 的背景图生成两册封面底图（2400 px 宽，JPEG）。

底图本身不排字，书名与作者由 _bookkit 构建时叠加（repos.json 里 cover_overlay: true）。
用法：python books/code/make_covers.py
"""
from pathlib import Path

from PIL import Image, ImageEnhance

SRC = Path(r"E:/Study/0-logo")
OUT = Path(__file__).resolve().parent.parent          # books/
W = 2400

PICKS = [("logo6.png", "intro"), ("logo29.png", "pro")]


def make(src: str, book: str, width: int = W) -> None:
    im = Image.open(SRC / src).convert("RGB")
    h = round(im.height * width / im.width)
    im = im.resize((width, h), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.04)
    dst = OUT / book / "images" / "cover.jpg"
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "JPEG", quality=88, optimize=True, progressive=True)
    print(book, dst.stat().st_size // 1024, "KB", im.size)


if __name__ == "__main__":
    for src, book in PICKS:
        make(src, book)
