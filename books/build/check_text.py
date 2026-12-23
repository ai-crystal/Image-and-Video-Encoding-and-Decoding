# -*- coding: utf-8 -*-
"""单册正文快速体检（不检查站点文件），供写作阶段使用。

用法：python books/build/check_text.py intro        # 整册
      python books/build/check_text.py intro 03     # 只查第 3 章
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"
CODE = ROOT / "books" / "code"
BAN = ["首先，", "其次，", "总而言之", "值得注意的是", "不难发现", "让我们一起",
       "在当今时代", "本章将", "本章小结", "要点回顾", "综上所述", "众所周知",
       "随着科技的", "随着技术", "总的来说", "综上可见", "接下来我们",
       "我们可以看到", "在当今", "不得不说", "值得一提的是", "需要注意的是",
       "换句话说", "事实上", "毫无疑问", "赋能", "抓手", "本节将",
       "我们将看到", "让我们", "一起来看", "毋庸置疑", "显而易见",
       "众所周知的是", "在这个信息爆炸", "在数字化时代", "在科技飞速发展"]
BAD_TITLE = set("$&%#{}<>|\\")


def han(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def main() -> None:
    name = sys.argv[1]
    only = int(sys.argv[2]) if len(sys.argv) > 2 else None
    book = BOOKS / name
    struct = json.loads((book / "structure.json").read_text(encoding="utf-8"))
    chs = []
    for part in struct.get("parts", []):
        for ch in part.get("chapters", []):
            chs.append(book / "chapters" / (ch if ch.endswith(".md") else ch + ".md"))
    probs = []
    total = 0
    for n, p in enumerate(chs, 1):
        if only is not None and n != only:
            continue
        if not p.exists() or not p.read_text(encoding="utf-8").strip():
            probs.append("缺章 %s" % p.name)
            continue
        text = p.read_text(encoding="utf-8")
        c = han(text)
        total += c
        if c < 2900:
            probs.append("%s 字数偏少：%d" % (p.name, c))
        if c > 5200:
            probs.append("%s 字数偏多：%d" % (p.name, c))
        first = text.lstrip().splitlines()[0] if text.strip() else ""
        m = re.match(r"^#\s+第\s*(\d+)\s*章\s*(.+)$", first)
        if not m:
            probs.append("%s 缺少“# 第 N 章　标题”标题" % p.name)
        else:
            if int(m.group(1)) != n:
                probs.append("%s 章号不符：%s" % (p.name, m.group(1)))
            bad = [ch for ch in m.group(2) if ch in BAD_TITLE]
            if bad:
                probs.append("%s 章标题含特殊字符：%s" % (p.name, "".join(bad)))
        for w in BAN:
            if w in text:
                probs.append("%s 出现套话“%s”" % (p.name, w))
        if re.search(r"\\label\b|\\ref\b|\\textunderscore", text):
            probs.append("%s 使用了 KaTeX 不支持的 \\label/\\ref/\\textunderscore" % p.name)
        imgs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
        for img in imgs:
            if img.startswith("http"):
                continue
            if not (p.parent / img).resolve().exists():
                probs.append("%s 图片缺失：%s" % (p.name, img))
            # 绘图脚本是否存在
            mm = re.match(r"\.\./images/ch(\d+)/(fig(\d+)-(\d+)\.png)", img)
            if mm:
                scr = CODE / name / ("ch%s" % mm.group(1)) / ("fig%s-%s.py" % (mm.group(3), mm.group(4)))
                if not scr.exists():
                    probs.append("%s 缺绘图脚本：%s" % (p.name, scr.relative_to(ROOT)))
            else:
                probs.append("%s 图片路径不符合 ../images/chNN/figNN-M.png：%s" % (p.name, img))
        figs = re.findall(r"!\[图\s*(\d+)-(\d+)", text)
        if len(figs) < 2:
            probs.append("%s 插图偏少：%d（至少 2 张）" % (p.name, len(figs)))
        for a, b in figs:
            if int(a) != n:
                probs.append("%s 图号章号不符：图 %s-%s" % (p.name, a, b))
        if text.count(":::") % 2:
            probs.append("%s 的 ::: 数量为奇数" % p.name)
        heads = re.findall(r"^##\s+(.+)$", text, re.M)
        if len(heads) < 5:
            probs.append("%s 小节数偏少（%d）" % (p.name, len(heads)))
        for h in heads:
            if not re.match(r"^\d+\.\d+\s", h):
                probs.append("%s 二级标题缺少编号：%s" % (p.name, h))
            bad = [ch for ch in h if ch in BAD_TITLE]
            if bad:
                probs.append("%s 节标题含特殊字符：%s" % (p.name, h))
        if re.search(r"^###\s", text, re.M):
            probs.append("%s 出现了三级标题（只用 # 与 ##）" % p.name)
        inside = False
        for line in text.splitlines():
            if line.lstrip().startswith("```"):
                if not inside:
                    if not line.strip()[3:].strip():
                        probs.append("%s 有未标语言的代码块" % p.name)
                    inside = True
                else:
                    inside = False
        if len(re.findall(r"^\s*```", text, re.M)) % 2:
            probs.append("%s 代码围栏数量为奇数" % p.name)
        # 粗体与行内公式的基本配对
        _nofence = re.sub(r"```.*?```", "", text, flags=re.S)
        if _nofence.count("**") % 2:
            probs.append("%s 的 ** 数量为奇数" % p.name)
        # 控制字符（早期脚本留下的 \r \t 等）
        if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", text):
            probs.append("%s 含有控制字符" % p.name)
    if only is None:
        for part in struct.get("parts", []):
            pf = book / part["file"]
            if not pf.exists() or not pf.read_text(encoding="utf-8").strip():
                probs.append("缺分编导语 " + part["file"])
    print("== %s：正文 %d 字，%d 个问题" % (name, total, len(probs)))
    for x in probs:
        print("   -", x)
    if probs:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
