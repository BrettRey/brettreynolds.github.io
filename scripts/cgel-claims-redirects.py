#!/usr/bin/env python3
"""Turn the old /cgel-claims/ pages into redirects to /cgel-commentary/.

The CGEL commentary moved from /cgel-claims/ to /cgel-commentary/ on
2026-12-19. GitHub Pages can't send HTTP redirects, so every old HTML page
(index, guide, data, families and each CG-NNNN page, retired ones included)
becomes a small page that forwards to the same path under the new address,
keeping any #fragment, and names the new address as canonical.

Run once from the website root: python3 scripts/cgel-claims-redirects.py
It rewrites only cgel-claims/**/index.html and cgel-claims/llms.txt, and
refuses to write a redirect to a page that doesn't exist at the new address.
"""
import html
import os
import sys

OLD, NEW = 'cgel-claims', 'cgel-commentary'
ORIGIN = 'https://brettreynolds.ca'

STUB = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>CGEL commentary (moved)</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{abs}">
<meta http-equiv="refresh" content="0; url={rel}">
<script>location.replace({js} + location.hash);</script>
</head>
<body>
<p>The CGEL commentary has moved. This page is now at <a href="{rel}">{shown}</a>.</p>
</body>
</html>
'''

LLMS = f'''# CGEL commentary (moved)

> The CGEL commentary moved to {ORIGIN}/{NEW}/ on 2026-12-19. Its machine-readable files are listed at {ORIGIN}/{NEW}/llms.txt; the per-entry files are now entries.json and entries.jsonl.
'''


def main():
    if not os.path.isdir(OLD) or not os.path.isdir(NEW):
        sys.exit(f'run from the website root, with both {OLD}/ and {NEW}/ present')
    written, missing = 0, []
    for dirpath, _, files in os.walk(OLD):
        if 'index.html' not in files:
            continue
        sub = os.path.relpath(dirpath, OLD)
        sub = '' if sub == '.' else sub + '/'
        if not os.path.exists(os.path.join(NEW, sub, 'index.html')):
            missing.append(sub)
            continue
        rel = f'/{NEW}/{sub}'
        page = STUB.format(abs=html.escape(ORIGIN + rel), rel=html.escape(rel),
                           js='"' + rel + '"', shown=html.escape(f'brettreynolds.ca{rel}'))
        with open(os.path.join(dirpath, 'index.html'), 'w') as f:
            f.write(page)
        written += 1
    if missing:
        sys.exit(f'no page at the new address for: {", ".join(missing[:10])}')
    with open(os.path.join(OLD, 'llms.txt'), 'w') as f:
        f.write(LLMS)
    print(f'{written} redirect pages written under {OLD}/')


if __name__ == '__main__':
    main()
