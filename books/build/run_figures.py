# -*- coding: utf-8 -*-
"""重画插图：运行 books/code/<册>/ch*/ 下的全部绘图脚本。

用法：
    python books/build/run_figures.py            # 全部册
    python books/build/run_figures.py intro          # 只画某一册
    python books/build/run_figures.py intro 03       # 只画某册某一章（03 与 3 都可以）
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "books" / "code"


def main() -> None:
    book = sys.argv[1] if len(sys.argv) > 1 else None
    chap = sys.argv[2] if len(sys.argv) > 2 else None
    scripts = sorted(CODE.glob("*/ch*/*.py"))
    if book:
        scripts = [p for p in scripts if p.parts[-3] == book]
    if chap:
        want = int(chap.lstrip("0") or "0")
        scripts = [p for p in scripts
                   if int(p.parts[-2].lstrip("ch").lstrip("0") or "0") == want]
    if not scripts:
        print("没有找到绘图脚本")
        return
    failed = 0
    for p in scripts:
        print("--", p.relative_to(ROOT))
        r = subprocess.run([sys.executable, str(p)], cwd=str(p.parent))
        if r.returncode:
            failed += 1
            print("   失败：", p)
    print("脚本 %d 个，失败 %d 个" % (len(scripts), failed))
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
