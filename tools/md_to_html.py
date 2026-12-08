#!/usr/bin/env python3
"""Markdown report -> styled HTML for PDF printing. usage: md_to_html.py <in.md> <out.html> <title>"""
import sys, markdown
src, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
body = markdown.markdown(open(src, encoding='utf-8').read(), extensions=['tables'])
css = """
@page { size: A4 landscape; margin: 14mm 14mm 16mm 14mm; }
body { font-family: 'Noto Sans', 'Noto Sans Devanagari', 'Noto Sans Bengali', 'Noto Sans Tamil', 'Noto Sans Telugu',
       'Noto Sans Kannada', 'Noto Sans Malayalam', 'Noto Sans Gujarati', 'Noto Sans Gurmukhi', 'Noto Sans Oriya', sans-serif;
       font-size: 10pt; line-height: 1.45; color: #1d1d1f; }
h1 { font-size: 19pt; margin: 0 0 6pt; color: #111; }
h2 { font-size: 13pt; margin: 16pt 0 6pt; padding-bottom: 3pt; border-bottom: 1.5px solid #c9c9d1; color: #222; break-after: avoid; }
h3 { font-size: 11pt; margin: 12pt 0 4pt; color: #222; break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9pt; font-variant-numeric: tabular-nums; }
th { background: #eef0f5; text-align: left; font-weight: 600; }
th, td { border: 1px solid #d3d5dc; padding: 4pt 6pt; vertical-align: top; }
tr { break-inside: avoid; }
tbody tr:nth-child(even) td { background: #fafbfc; }
tbody tr:last-child td strong { color: #000; }
code { font-family: 'Noto Sans Mono', monospace; font-size: 8.5pt; background: #f2f3f6; padding: 0 3px; border-radius: 3px; }
ol, ul { margin: 4pt 0 8pt 16pt; padding: 0; } li { margin: 2pt 0; }
"""
open(out, 'w', encoding='utf-8').write(f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>{css}</style></head><body>{body}</body></html>")
