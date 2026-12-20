# -*- coding: utf-8 -*-
"""一次性脚本：把第 46 周（模块14）插到原第 25 周之后，并顺延后续周号与日期。

只重排周块顺序、重写每块头部的 w/date 和注释周号，周内 daily 内容原样不动。
"""
import re
import sys
from datetime import date, timedelta

PATH = "plan_data.py"
START = date(2026, 12, 20)

with open(PATH, "r", encoding="utf-8") as f:
    text = f.read()

block_re = re.compile(
    r"    # -{16} 第 \d+ 周[^\n]*\n    \{.*?\n    \},\n",
    re.S,
)
matches = list(block_re.finditer(text))
if len(matches) != 46:
    print("unexpected block count:", len(matches))
    sys.exit(1)

blocks = [m.group(0) for m in matches]
module14_idx = [i for i, b in enumerate(blocks) if "14 Python 生态" in b]
if len(module14_idx) != 1 or module14_idx[0] != 45:
    print("module14 block not at end:", module14_idx)
    sys.exit(1)

new_blocks = blocks[:25] + [blocks[45]] + blocks[25:45]

out_blocks = []
for i, b in enumerate(new_blocks):
    new_w = i + 1
    s = START + timedelta(days=(new_w - 1) * 7)
    e = s + timedelta(days=6)
    datestr = f"{s.month:02d}/{s.day:02d}-{e.month:02d}/{e.day:02d}"

    # 重写 w / date（仅第一处）
    b, n = re.subn(
        r'"w": \d+, "date": "[^"]+"',
        f'"w": {new_w}, "date": "{datestr}"',
        b,
        count=1,
    )
    if n != 1:
        print("header replace failed at", new_w)
        sys.exit(1)

    # 重写注释里的周号
    if "14 Python 生态" in b:
        b = re.sub(
            r"^    # -{16} 第 \d+ 周.*$",
            "    # ---------------- 第 26 周【模块14压缩版】----------------",
            b,
            count=1,
            flags=re.M,
        )
    else:
        b = re.sub(
            r"^(    # -{16} 第 )\d+( 周.*)$",
            rf"\g<1>{new_w}\g<2>",
            b,
            count=1,
            flags=re.M,
        )
    out_blocks.append(b)

start_off = matches[0].start()
end_off = matches[-1].end()
new_text = text[:start_off] + "".join(out_blocks) + text[end_off:]

with open(PATH, "w", encoding="utf-8") as f:
    f.write(new_text)
print("reordered ok: module14 -> week 26, total blocks", len(out_blocks))
