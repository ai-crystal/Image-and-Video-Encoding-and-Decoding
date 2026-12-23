# -*- coding: utf-8 -*-
"""给 output/ 下的 PDF 补上书名、作者、年份等元数据（bookkit 只写标题）。

用法：python books/build/stamp_meta.py
"""
from __future__ import annotations

import json
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"


def main() -> None:
    for book in sorted(BOOKS.iterdir()):
        meta_file = book / "book.json"
        if not meta_file.exists():
            continue
        meta = json.loads(meta_file.read_text(encoding="utf-8"))
        pdf = ROOT / "output" / meta["pdf"]
        if not pdf.exists():
            print("[跳过] 没有 PDF:", pdf.name)
            continue
        doc = pymupdf.open(pdf)
        doc.set_metadata({
            "title": meta.get("volume_full") or meta.get("volume") or meta.get("title", ""),
            "author": meta.get("author", ""),
            "subject": meta.get("subject") or meta.get("subtitle", ""),
            "keywords": (meta.get("keywords") if isinstance(meta.get("keywords"), str)
                         else ", ".join(meta.get("keywords") or [])),
            "creator": "bookkit",
            "producer": doc.metadata.get("producer") or "Skia/PDF",
        })
        doc.saveIncr()
        doc.close()
        print("[ok]", pdf.name)


if __name__ == "__main__":
    main()
