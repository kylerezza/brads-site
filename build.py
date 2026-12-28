#!/usr/bin/env python3
"""Builds brads.io into docs/ (served by GitHub Pages): every page sends the visitor to its gyra.io equivalent.

brads.io was the studio's old name; gyra replaced it on 2026-11-12. GitHub Pages cannot send a 301, so each page
is an instant (0-second) meta refresh, which Google treats as a permanent redirect, plus rel=canonical and a plain link.

Run:  python3 build.py
Edit REDIRECTS below, run it, commit docs/, push.
Standard library only.
"""
from __future__ import annotations

import html
import shutil
from pathlib import Path

DOMAIN = "brads.io"
TARGET = "https://gyra.io"

# file in docs/ -> (path on gyra.io, what the page is called)
REDIRECTS = {
    "index.html": ("/stitchwell/", "Stitchwell"),
    "stitchwell/index.html": ("/stitchwell/", "Stitchwell"),
    "privacy/index.html": ("/privacy/", "Privacy policy"),
    "privacy/stitchwell/index.html": ("/stitchwell/privacy/", "Stitchwell privacy policy"),
    "support/index.html": ("/support/", "Support"),
    "terms/index.html": ("/terms/", "Terms of use"),
    # GitHub Pages serves this for every other address.
    "404.html": ("/", "gyra"),
}

OUT = Path(__file__).resolve().parent / "docs"


def page(path: str, name: str) -> str:
    url = html.escape(TARGET + path)
    shown = html.escape((TARGET + path).removeprefix("https://").rstrip("/"))
    name = html.escape(name)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url={url}">
<link rel="canonical" href="{url}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} · moved to gyra.io</title>
<style>
:root {{ color-scheme: light dark; }}
body {{ margin: 0; min-height: 100vh; display: grid; place-content: center; padding: 24px; box-sizing: border-box;
  font: 18px/1.6 -apple-system, BlinkMacSystemFont, system-ui, "Segoe UI", Roboto, sans-serif; }}
p {{ margin: 0; }}
</style>
</head>
<body>
<p>brads is now gyra. This page has moved to <a href="{url}">{shown}</a>.</p>
</body>
</html>
"""


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "CNAME").write_text(DOMAIN)
    (OUT / ".nojekyll").write_text("")
    for rel, (path, name) in REDIRECTS.items():
        file = OUT / rel
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(page(path, name), encoding="utf-8")
    print(f"Built {len(REDIRECTS)} redirect pages into {OUT}")


if __name__ == "__main__":
    main()
