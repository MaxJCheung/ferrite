#!/usr/bin/env python3
"""Count or dump the unique Rust string literals in the UI sources.

    python tools/ui_strings.py count
    python tools/ui_strings.py dump > en.tsv

This is rough and intentionally read-only: it includes literals used for logic too.
The localization table should be curated from its output, not used blindly.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
FILES = [
    *sorted((ROOT / 'crates/ferrite-app/src').rglob('*.rs')),
    ROOT / 'crates/ferrite-ui/src/widgets.rs',
    ROOT / 'crates/ferrite-ui/src/home.rs',
    ROOT / 'crates/ferrite-ui/src/boot.rs',
]
LITERAL = re.compile(r'"((?:[^"\\\n]|\\.)*)"')


def literals():
    seen = set()
    for f in FILES:
        try:
            text = f.read_text(encoding='utf-8', errors='replace')
        except OSError:
            continue
        for m in LITERAL.finditer(text):
            v = m.group(1)
            if v:
                seen.add(v)
    return sorted(seen)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'count'
    vals = literals()
    if mode == 'dump':
        for v in vals:
            print(v)
    else:
        print(f'files={len(FILES)} unique_literals={len(vals)}')


if __name__ == '__main__':
    main()