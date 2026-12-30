#!/usr/bin/env python3
"""Check mkdocs.yml nav entries, orphaned docs/*.md files, and broken internal links."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MKDOCS = os.path.join(ROOT, "mkdocs.yml")
DOCS = os.path.join(ROOT, "docs")


def main() -> int:
    with open(MKDOCS, encoding="utf-8") as f:
        mk_lines = f.readlines()

    nav_paths = []
    for line in mk_lines:
        stripped = line.lstrip()
        if stripped.startswith("#"):
            continue
        m = re.search(r":\s+([A-Za-z0-9_./-]+\.md)\s*$", line)
        if m:
            nav_paths.append(m.group(1))

    missing_nav = [p for p in nav_paths if not os.path.exists(os.path.join(DOCS, p))]

    all_docs = []
    for dirpath, _, filenames in os.walk(DOCS):
        for fn in filenames:
            if fn.endswith(".md"):
                rel = os.path.relpath(os.path.join(dirpath, fn), DOCS).replace("\\", "/")
                all_docs.append(rel)

    nav_set = set(nav_paths)
    orphaned = sorted(p for p in all_docs if p not in nav_set)

    broken_links = []
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for rel in sorted(all_docs):
        full = os.path.join(DOCS, rel)
        with open(full, encoding="utf-8", errors="ignore") as f:
            txt = f.read()
        for m in link_re.finditer(txt):
            target = m.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(full), target))
            if not os.path.exists(resolved):
                broken_links.append((rel, target))

    print(f"Nav entries: {len(nav_paths)} | Missing nav files: {len(missing_nav)} | Orphaned docs: {len(orphaned)} | Broken internal links: {len(broken_links)}")
    if missing_nav:
        print("\nMISSING NAV FILES:")
        for p in missing_nav:
            print(f"  - {p}")
    if orphaned:
        print("\nORPHANED DOCS (not in mkdocs.yml nav):")
        for p in orphaned:
            print(f"  - {p}")
    if broken_links:
        print("\nBROKEN INTERNAL LINKS:")
        for src, tgt in broken_links:
            print(f"  - {src} -> {tgt}")

    return 1 if (missing_nav or broken_links) else 0


if __name__ == "__main__":
    sys.exit(main())
