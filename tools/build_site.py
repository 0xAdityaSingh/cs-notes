# Builds a static HTML site from the Obsidian vault into docs/ (served by GitHub Pages).
# Usage: python3 tools/build_site.py   (needs: pip install markdown)
# Handles callouts (collapsible), [[wikilinks]], ![[image.svg]] embeds, ![[*.base]] progress tables,
# Mermaid diagrams, code highlighting, search and a per-page "done" checkbox stored in the browser.
import html, json, os, re, shutil
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs')  # docs/ so GitHub Pages can serve it
SECTIONS = [  # folder, title (order = navigation order)
    ('problems', 'DSA Problems'), ('os', 'Operating Systems'), ('cn', 'Computer Networks'),
    ('lld', 'Low-Level Design'), ('dbms', 'DBMS'), ('oops', 'OOPs'),
]
INDEX = {'problems': '00-index', 'os': '00-os-index', 'cn': '00-cn-index', 'lld': '00-lld-index', 'dbms': '00-dbms-index', 'oops': '00-oops-index'}


def frontmatter(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m: return {}, text
    meta, key = {}, None
    for line in m[1].split('\n'):
        if line.startswith('  - ') and key:
            meta.setdefault(key, []).append(line[4:].strip())
        elif ':' in line:
            key, val = line.split(':', 1)
            val = val.strip()
            if val.startswith('[') and val.endswith(']'): val = [v.strip() for v in val[1:-1].split(',') if v.strip()]
            elif val == '': val = []  # a YAML list follows on "  - item" lines
            meta[key.strip()] = val.strip('"') if isinstance(val, str) else val
    return meta, text[m.end():]


pages = {}  # stem -> dict(path, meta, body, section)
for folder, _ in SECTIONS:
    for f in sorted(os.listdir(os.path.join(ROOT, folder))):
        if f.endswith('.md'):
            meta, body = frontmatter(open(os.path.join(ROOT, folder, f)).read())
            pages[f[:-3]] = dict(path=f'{folder}/{f[:-3]}.html', meta=meta, body=body, section=folder)


def loosen_lists(md):
    """Obsidian allows a list right after a paragraph line; Python-Markdown needs a blank line first."""
    out, in_code = [], False
    for line in md.split('\n'):
        if line.startswith('```'): in_code = not in_code
        is_item = re.match(r'\s*([-*]|\d+\.)\s', line)
        if not in_code and is_item and out and out[-1].strip() and not re.match(r'\s*([-*]|\d+\.)\s|\|', out[-1]):
            out.append('')
        out.append(line)
    return '\n'.join(out)


CALLOUT = re.compile(r'^> ?\[!(\w+)\]([-+]?)\s*(.*)$')


def render_md(md):
    """Markdown -> HTML, turning Obsidian callouts into <details>/<div> blocks."""
    lines, out, blocks, i = md.split('\n'), [], [], 0
    while i < len(lines):
        m = CALLOUT.match(lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        kind, fold, title = m[1].lower(), m[2], m[3] or m[1].title()
        i += 1; body = []
        while i < len(lines) and lines[i].startswith('>'):
            body.append(re.sub(r'^> ?', '', lines[i])); i += 1
        inner = render_md('\n'.join(body))
        title_html = markdown.markdown(title).removeprefix('<p>').removesuffix('</p>')
        if fold:
            blocks.append(f'<details class="callout {kind}"{" open" if fold == "+" else ""}><summary>{title_html}</summary><div class="callout-body">{inner}</div></details>')
        else:
            blocks.append(f'<div class="callout {kind}"><div class="callout-title">{title_html}</div><div class="callout-body">{inner}</div></div>')
        out += ['', f'CALLOUTBLOCK{len(blocks) - 1}X', '']
    text = markdown.markdown(loosen_lists('\n'.join(out)), extensions=['tables', 'fenced_code', 'nl2br', 'sane_lists'])
    for n, b in enumerate(blocks):
        text = text.replace(f'<p>CALLOUTBLOCK{n}X</p>', b)
    return text


def progress_table(section, rel):
    rows = sorted((p for p in pages.values() if p['section'] == section and (p['meta'].get('order') or p['meta'].get('number'))),
                  key=lambda p: int(p['meta'].get('order') or p['meta'].get('number')))
    has_kind = any('kind' in p['meta'] for p in rows)
    head = '<tr><th>#</th><th>Title</th>' + ('<th>Type</th>' if has_kind else '') + '<th>Difficulty</th><th>' + ('Topics' if section == 'problems' else 'Module') + '</th><th>Done</th></tr>'
    body = []
    for p in rows:
        m = p['meta']; diff = m.get('difficulty', '')
        extra = ', '.join(m['topics']) if section == 'problems' and isinstance(m.get('topics'), list) else html.escape(m.get('module_name', ''))
        body.append(
            f'<tr><td>{m.get("order") or m.get("number")}</td><td><a href="{rel}{p["path"]}">{html.escape(m.get("title", ""))}</a></td>'
            + (f'<td>{m.get("kind", "")}</td>' if has_kind else '')
            + (f'<td><span class="badge {diff.lower()}">{diff}</span></td>' if diff else '<td></td>')
            + f'<td>{extra}</td><td><input type="checkbox" class="done" data-page="{p["path"]}" data-default="{int(m.get("status", "todo") != "todo")}"></td></tr>')
    return f'<p class="progress-summary" data-section="{section}"></p><div class="table-wrap"><table class="progress">{head}{"".join(body)}</table></div>'


def link_wikis(html_text, rel, section):
    def fix(seg):
        def embed(m):
            target = m[1].strip()
            if target.endswith('.base'): return progress_table(section, rel)
            return f'<img src="{rel}assets/{target}" alt="{html.escape(target)}" loading="lazy">'
        seg = re.sub(r'!\[\[([^\]]+)\]\]', embed, seg)
        def link(m):
            target, text = m[1].rstrip('\\'), m[2] or m[1]
            stem = target.split('/')[-1]
            if stem not in pages: return html.escape(text)
            return f'<a href="{rel}{pages[stem]["path"]}">{text}</a>'
        return re.sub(r'\[\[([^\]|]+?)(?:\\?\|([^\]]+))?\]\]', link, seg)
    parts = re.split(r'(<pre.*?</pre>|<code.*?</code>)', html_text, flags=re.S)
    return ''.join(p if i % 2 else fix(p) for i, p in enumerate(parts))


def mermaid(html_text):
    return re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>', r'<pre class="mermaid">\1</pre>', html_text, flags=re.S)


def page_html(title, content, rel, page_path=None):
    nav = ''.join(f'<a href="{rel}{folder}/{INDEX[folder]}.html">{name}</a>' for folder, name in SECTIONS)
    done = (f'<label class="mark-done"><input type="checkbox" class="done" data-page="{page_path}" data-default="0"> Mark as done</label>'
            if page_path else '')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · CS Notes</title>
<link rel="stylesheet" href="{rel}assets/style.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github.min.css" media="(prefers-color-scheme: light)">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css" media="(prefers-color-scheme: dark)">
</head><body data-root="{rel}">
<header><a class="brand" href="{rel}index.html">CS Notes</a><nav>{nav}</nav>
<div class="search"><input id="q" type="search" placeholder="Search pages…" autocomplete="off"><div id="results"></div></div></header>
<main>{done}{content}</main>
<script src="{rel}assets/search-index.js"></script>
<script src="{rel}assets/app.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/sql.min.js"></script>
<script>hljs.highlightAll();</script>
<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
mermaid.initialize({{ startOnLoad: true, theme: matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "default" }});
</script>
</body></html>'''


# ---- build ----
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, 'assets'))
for f in os.listdir(os.path.join(ROOT, 'assets')):
    shutil.copy(os.path.join(ROOT, 'assets', f), os.path.join(OUT, 'assets', f))
tools = os.path.dirname(os.path.abspath(__file__))
for f in ('style.css', 'app.js'):
    shutil.copy(os.path.join(tools, f), os.path.join(OUT, 'assets', f))

search = []
for stem, p in pages.items():
    rel = '../'
    content = mermaid(link_wikis(render_md(p['body']), rel, p['section']))
    title = p['meta'].get('title') or (re.search(r'^# (.+)$', p['body'], re.M) or [None, stem])[1]
    is_topic = bool(p['meta'].get('order') or p['meta'].get('number'))
    os.makedirs(os.path.join(OUT, p['section']), exist_ok=True)
    open(os.path.join(OUT, p['path']), 'w').write(page_html(title, content, rel, p['path'] if is_topic else None))
    search.append({'t': title, 'u': p['path'], 's': dict(SECTIONS)[p['section']]})

cards = ''.join(
    f'<a class="card" href="{folder}/{INDEX[folder]}.html"><h2>{name}</h2>'
    f'<p>{sum(1 for p in pages.values() if p["section"] == folder and (p["meta"].get("order") or p["meta"].get("number")))} pages</p>'
    f'<p class="progress-summary" data-section="{folder}"></p></a>' for folder, name in SECTIONS)
home = f'<h1>CS Notes</h1><p>Interview prep notes: DSA problems plus Operating Systems, Computer Networks, Low-Level Design, DBMS and OOPs. Progress is saved in this browser.</p><div class="cards">{cards}</div>'
open(os.path.join(OUT, 'index.html'), 'w').write(page_html('Home', home, ''))

sections_js = {folder: [p['path'] for p in pages.values() if p['section'] == folder and (p['meta'].get('order') or p['meta'].get('number'))] for folder, _ in SECTIONS}
defaults = [p['path'] for p in pages.values() if p['meta'].get('status', 'todo') != 'todo']
open(os.path.join(OUT, 'assets', 'search-index.js'), 'w').write(
    f'window.SEARCH = {json.dumps(search)};\nwindow.SECTIONS = {json.dumps(sections_js)};\nwindow.DONE_DEFAULTS = {json.dumps(defaults)};\n')
open(os.path.join(OUT, '.nojekyll'), 'w').close()  # serve files as-is, no Jekyll processing
print(f'built {len(pages) + 1} pages into {OUT}')
