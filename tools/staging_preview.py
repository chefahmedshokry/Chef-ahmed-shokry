#!/usr/bin/env python3
"""Points a COPY of the site at a staging Supabase project.

    python3 tools/staging_preview.py <copy-dir> <staging-ref> <publishable-key>

Rewrites the browser config and both connect-src policies. Refuses production,
secret keys and the checkout that holds this script.
"""
import pathlib
import re
import sys

PRODUCTION = "urizurpevvnlegkwvkzq"
TARGETS = ("auth/config.js", "vercel.json", "haccp-central.html")


def main(directory, ref, key):
    root = pathlib.Path(directory).resolve()
    if root == pathlib.Path(__file__).resolve().parents[1]:
        sys.exit("refused: use a copy, not this checkout")
    if not re.fullmatch(r"[a-z]{20}", ref) or ref == PRODUCTION:
        sys.exit("refused: staging ref is invalid or is production")
    if not re.fullmatch(r"sb_publishable_[A-Za-z0-9_-]+", key):
        sys.exit("refused: only a publishable key may go into the browser config")

    changed = {}
    for name in TARGETS:
        text = (root / name).read_text(encoding="utf-8")
        if PRODUCTION not in text:
            sys.exit(f"refused: {name} does not point at production, so it is not a clean copy")
        text = text.replace(PRODUCTION, ref)
        if name == "auth/config.js":
            text, count = re.subn(r'sb_publishable_[A-Za-z0-9_-]+', key, text)
            if count != 1:
                sys.exit("refused: expected exactly one key in auth/config.js")
        changed[name] = text
    for name, text in changed.items():
        (root / name).write_text(text, encoding="utf-8")

    # Nothing the browser loads may still name production, apart from the read-only guard.
    left = [
        str(path.relative_to(root))
        for pattern in ("*.html", "*.js", "*.json")
        for path in root.rglob(pattern)
        if path.relative_to(root).parts[0] not in ("tests", "tools", "docs", "node_modules")
        and str(path.relative_to(root)) != "auth/shared.js"
        and PRODUCTION in path.read_text(encoding="utf-8", errors="ignore")
    ]
    if left:
        sys.exit("production is still named in: " + ", ".join(left))
    print("staging copy ready:", ", ".join(TARGETS))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
