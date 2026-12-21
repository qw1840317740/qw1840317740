#!/usr/bin/env python3
"""Rebuild all trilingual portfolio visual banners, panels, and PDFs in one command.

Optional contact environment variables:
  PORTFOLIO_EMAIL=you@example.com
  PORTFOLIO_WEBSITE=yourdomain.dev
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent


def main() -> None:
    subprocess.run([sys.executable, str(TOOLS / "build_visuals.py")], check=True)
    subprocess.run([sys.executable, str(TOOLS / "build_pdfs.py")], check=True)
    print("All visual assets and PDFs rebuilt successfully.")


if __name__ == "__main__":
    main()
