#!/usr/bin/env python3
"""Adds datePublished + dateModified to every Article JSON-LD that lacks them.
Run from your site folder:  python add_dates.py
Edit PUBLISHED / MODIFIED below first. A .bak copy of each changed file is kept."""
import os, re, shutil
PUBLISHED = "2026-11-20"   # <- apni site/page ki publish date
MODIFIED  = "2026-12-14"   # <- last update date
changed = skipped = 0
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if d not in (".git", "node_modules", ".vercel")]
    for f in files:
        if not f.endswith(".html"): continue
        p = os.path.join(root, f)
        s = open(p, encoding="utf-8").read()
        m = re.search(r'("@type"\s*:\s*"Article"\s*,)', s)
        if not m or "datePublished" in s:
            skipped += 1; continue
        ins = m.group(1) + f'\n        "datePublished": "{PUBLISHED}",\n        "dateModified": "{MODIFIED}",'
        shutil.copy(p, p + ".bak")
        open(p, "w", encoding="utf-8").write(s[:m.start()] + ins + s[m.end():])
        changed += 1; print("updated", p)
print(f"done: {changed} updated, {skipped} skipped (no Article schema or already has dates)")
