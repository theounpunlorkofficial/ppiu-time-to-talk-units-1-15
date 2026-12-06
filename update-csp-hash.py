#!/usr/bin/env python3
"""Recompute the CSP script hash in index.html.

Run this after EVERY edit to the inline <script> in index.html:
    python3 tools/update-csp-hash.py
If the hash in the Content-Security-Policy <meta> does not match the inline script,
browsers block the script and the site shows an empty page.
"""
import re, hashlib, base64, pathlib, sys

p = pathlib.Path(__file__).resolve().parent.parent / "index.html"
html = p.read_text(encoding="utf-8")
scripts = [m for m in re.finditer(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S) if m.group(1).strip()]
if len(scripts) != 1:
    sys.exit(f"Expected exactly 1 inline <script>, found {len(scripts)}. Update this tool if you add more.")
digest = base64.b64encode(hashlib.sha256(scripts[0].group(1).encode("utf-8")).digest()).decode()
new, n = re.subn(r"'sha256-[A-Za-z0-9+/=]+'", f"'sha256-{digest}'", html, count=1)
if n != 1:
    sys.exit("No 'sha256-...' entry found in the CSP meta tag.")
if new != html:
    p.write_text(new, encoding="utf-8")
    print("Updated CSP hash ->", digest)
else:
    print("CSP hash already correct:", digest)
