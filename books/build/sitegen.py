# -*- coding: utf-8 -*-
"""生成站点导航：各册 README.md、_sidebar.md 与系列根 _sidebar.md。

章节顺序与标题都从 structure.json 与各章一级标题读取，不依赖文件名排序。
用法：python books/build/sitegen.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"
SITE = "https://ai-crystal.github.io/Image-and-Video-Encoding-and-Decoding"

CN = "零一二三四五六七八九十"


def cn_num(n: int) -> str:
    if n <= 10:
        return CN[n] if n < 10 else "十"
    if n < 20:
        return "十" + CN[n - 10]
    return str(n)


def chapter_files(book: Path) -> list[Path]:
    struct = json.loads((book / "structure.json").read_text(encoding="utf-8"))
    out = []
    for part in struct.get("parts", []):
        for ch in part.get("chapters", []):
            out.append(book / "chapters" / (ch if ch.endswith(".md") else ch + ".md"))
    return out


def title_of(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return path.stem
    m = re.search(r"^#\s+(.+)$", text, re.M)
    if not m:
        return path.stem
    t = m.group(1).strip()
    t = re.sub(r"^第\s*[0-9一二三四五六七八九十百零〇]+\s*章[\s　]*", "", t)
    return t


def part_files(book: Path) -> list[dict]:
    struct = json.loads((book / "structure.json").read_text(encoding="utf-8"))
    return struct.get("parts", [])


def part_title(path: Path) -> str:
    try:
        m = re.search(r"^#\s+(.+)$", path.read_text(encoding="utf-8"), re.M)
        return m.group(1).strip() if m else path.stem
    except Exception:
        return path.stem


def write_book(book: Path) -> None:
    meta = json.loads((book / "book.json").read_text(encoding="utf-8"))
    name = book.name
    chs = chapter_files(book)
    parts = part_files(book)
    n = 0
    entries = []
    for part in parts:
        pf = book / part["file"]
        ptitle = part_title(pf)
        items = []
        for ch in part["chapters"]:
            n += 1
            f = book / "chapters" / (ch if ch.endswith(".md") else ch + ".md")
            items.append((n, title_of(f), f))
        entries.append((ptitle, items))

    # 分册首页
    lines = ["# %s" % meta["title"], "", "> %s" % meta["subtitle"], ""]
    blurb = meta.get("blurb")
    if isinstance(blurb, list):
        lines.extend([p + "\n" for p in blurb])
    elif blurb:
        lines.extend([blurb, ""])
    lines.append("共 %d 章" % n)
    lines.append("")
    pdf_href = (SITE + "/output/" + meta["pdf"]) if SITE else ("../../output/" + meta["pdf"])
    lines.append("[从第 1 章开始](chapters/ch01.md)　·　<a href=\"%s\" target=\"_blank\" "
                 "rel=\"noopener\" data-router-ignore>下载本册 PDF</a>" % pdf_href)
    lines.append("")
    lines.append("## 目录")
    lines.append("")
    for ptitle, items in entries:
        lines.append("### %s" % ptitle)
        lines.append("")
        for num, title, f in items:
            lines.append("- [第 %d 章　%s](%s)" % (num, title, f.relative_to(book).as_posix()))
        lines.append("")
    lines.append("### 附录")
    lines.append("")
    lines.append("- [术语中英对照](appendix/glossary.md)")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("[返回系列首页](../../README.md)")
    lines.append("")
    (book / "README.md").write_text("\n".join(lines), encoding="utf-8")

    # 分册侧栏
    sb = ["- [系列首页](/)", "- [本册首页](/books/%s/README.md)" % name, "",
          "- [前言](/books/%s/front/preface.md)" % name, ""]
    for ptitle, items in entries:
        sb.append("- **%s**" % ptitle)
        for num, title, f in items:
            sb.append("  - [第 %d 章　%s](/books/%s/chapters/%s)"
                      % (num, title, name, f.name))
        sb.append("")
    sb.append("- **附录**")
    sb.append("  - [术语中英对照](/books/%s/appendix/glossary.md)" % name)
    sb.append("")
    sb.append("- [下载 PDF](%s/output/%s ':ignore')" % (SITE, meta["pdf"]))
    sb.append("")
    (book / "_sidebar.md").write_text("\n".join(sb), encoding="utf-8")


def write_root() -> None:
    metas = []
    for d in sorted(BOOKS.iterdir()):
        if (d / "book.json").exists():
            metas.append((d, json.loads((d / "book.json").read_text(encoding="utf-8"))))
    metas.sort(key=lambda x: x[1].get("volume_no", 99))
    lines = ["- [系列首页](/)", ""]
    for d, meta in metas:
        title = meta.get("volume_full") or meta.get("volume", meta["title"])
        lines.append("- **%s**" % title)
        lines.append("  - [本册首页](/books/%s/README.md)" % d.name)
        lines.append("  - [下载 PDF](%s/output/%s ':ignore')" % (SITE, meta["pdf"]))
        lines.append("")
    (ROOT / "_sidebar.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    for d in sorted(BOOKS.iterdir()):
        if (d / "book.json").exists():
            write_book(d)
            print("ok", d.name)
    write_root()
