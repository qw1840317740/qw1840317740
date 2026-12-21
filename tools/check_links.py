#!/usr/bin/env python3
"""Verify that every local relative Markdown link and image in the portfolio repository resolves cleanly."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    missing: list[tuple[str, str]] = []
    md_files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        # Remove HTML comments before scanning links
        text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", text):
            raw = m.group(1).strip()
            if raw.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = raw.split("#", 1)[0]
            if not clean:
                continue
            target = (md.parent / clean).resolve()
            if not target.exists():
                missing.append((str(md.relative_to(ROOT)), raw))

    if missing:
        for src, target in missing:
            print(f"BROKEN: {src} -> {target}")
        return 1
    print(f"PASS · Verified all local links & images across {len(md_files)} Markdown files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
