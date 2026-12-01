#!/usr/bin/env python3
"""Subset Noto Sans SC to the characters the Chinese home prototype uses.

    python tools/zh_home_font.py [source.ttf]

The default source is the Windows copy of Noto Sans CJK SC. The output is
fonts/NotoSansSC-Home.ttf, committed so mkassets.py can regenerate assets.rs
without carrying the 17 MB full font around.
"""
import os
import sys

from fontTools import subset

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "fonts", "NotoSansSC-Home.ttf")
DEFAULT_SOURCE = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"

ASCII = "".join(chr(c) for c in range(0x20, 0x7F))
TSV = os.path.join(HERE, "..", "crates", "ferrite-app", "locales", "zh-CN.tsv")


def translated_chars():
    chars = []
    with open(TSV, encoding="utf-8") as f:
        for line in f:
            if '\t' in line:
                zh = line.rstrip('\n').split('\t', 1)[1]
                chars.extend(c for c in zh if c >= '\u4e00' and c <= '\u9fff')
    return "".join(dict.fromkeys(chars))


# Every Chinese character used by the committed translation table.
CJK_HOME = translated_chars()

def main() -> None:
    source = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SOURCE
    if not os.path.exists(source):
        raise SystemExit(f"source font not found: {source}")
    text = ASCII + CJK_HOME
    options = subset.Options()
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.notdef_outline = True
    options.recalc_bounds = True
    options.recalc_timestamp = False
    font = subset.load_font(source, options)
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(text=text)
    subsetter.subset(font)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    subset.save_font(font, OUT, options)
    print(f"wrote {os.path.relpath(OUT)} with {len(CJK_HOME)} CJK characters")

if __name__ == "__main__":
    main()