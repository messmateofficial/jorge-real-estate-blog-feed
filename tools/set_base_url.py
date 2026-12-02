#!/usr/bin/env python3
"""Switch the public host used for feed self-links and image URLs.

Usage: python3 tools/set_base_url.py https://NEW-HOST[/path]
Rewrites feeds/*.xml, articles/**/*.html and data/articles.json, and records the
host in data/base_url.txt. Article IDs (guid) and destination links are untouched.
"""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
cfg = root / "data" / "base_url.txt"
old = cfg.read_text().strip()
new = sys.argv[1].rstrip("/")
if not new.startswith("https://"):
    sys.exit("Base URL must start with https://")
n = 0
for p in [*root.glob("feeds/*.xml"), *root.glob("articles/**/*.html"), root / "data" / "articles.json"]:
    t = p.read_text(encoding="utf-8")
    if old in t:
        p.write_text(t.replace(old, new), encoding="utf-8"); n += 1
cfg.write_text(new + "\n")
print(f"{old} -> {new} in {n} files")
