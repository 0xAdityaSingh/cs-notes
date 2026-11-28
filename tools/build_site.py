# Builds a static HTML site from the Obsidian vault into docs/ (served by GitHub Pages).
# Usage: python3 tools/build_site.py   (needs: pip install markdown)
# Handles callouts (collapsible), [[wikilinks]], ![[image.svg]] embeds, Mermaid and code highlighting.
# Pages: home (syllabus map), one course page per section, one page per topic; search + progress live in app.js.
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


def link_wikis(html_text, rel, section):
    def fix(seg):
        def embed(m):
            target = m[1].strip()
            if target.endswith('.base'): return ''  # course pages render their own progress view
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


COLORS = {'problems': '#7c5cff', 'os': '#0e9f9a', 'cn': '#2f6bff', 'lld': '#e2702a', 'dbms': '#2a9d5c', 'oops': '#d23f97'}
BLURB = {
    'problems': 'Coding problems with examples, hints, and brute-force and optimal C++ solutions.',
    'os': 'Processes, scheduling, synchronization, deadlocks, memory, file systems, I/O and virtualization.',
    'cn': 'From the OSI model to TCP, DNS, TLS, Wi-Fi, rate limiting and load balancing.',
    'lld': 'SOLID, UML, all 23 design patterns, concurrency, and 13 interview problems in C++.',
    'dbms': 'SQL from SELECT to window functions, schema design, indexing, transactions and recovery, plus 91 practice problems.',
    'oops': 'Classes, inheritance, polymorphism, interfaces, generics and object lifecycle, in Java with C++ alongside.',
}
NAME = dict(SECTIONS)
TOTAL = sum(1 for p in pages.values() if p['meta'].get('order') or p['meta'].get('number'))
FONTS = 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=JetBrains+Mono:wght@400;500&display=swap'


def ordered(section):
    items = [p for p in pages.values() if p['section'] == section and (p['meta'].get('order') or p['meta'].get('number'))]
    return sorted(items, key=lambda p: int(p['meta'].get('order') or p['meta'].get('number')))


def groups(section):
    """[(module label, [pages])] in course order."""
    out = []
    for p in ordered(section):
        m = p['meta']
        label = f"Module {m['module']} · {m.get('module_name', '')}" if m.get('module') else 'All problems'
        if not out or out[-1][0] != label: out.append((label, []))
        out[-1][1].append(p)
    return out


def clean_body(body):
    body = re.sub(r'\n---\n[^\n]*\[\[[^\]]*index[^\]]*\]\][^\n]*\n?\Z', '\n', body)  # old Prev/Next footer
    body = re.sub(r'\A\s*# [^\n]*\n', '', body)                                      # title (rendered in header)
    body = re.sub(r'\A\s*<span class="badge[^\n]*\n', '', body)                      # badge row (rendered as meta)
    return body


def shell(title, rel, section, main, kind='page'):
    color = COLORS.get(section, '#7c5cff')
    tabs = ''.join(f'<a href="{rel}{f}/{INDEX[f]}.html" style="--c:{COLORS[f]}"{" aria-current=\"true\"" if f == section else ""}>{n}</a>'
                   for f, n in SECTIONS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · CS Notes</title>
<script>try{{var t=localStorage.getItem('cs-notes:theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{rel}assets/style.css">
</head><body class="{kind}" data-root="{rel}" data-section="{section or ''}" style="--c:{color}">
<header class="topbar">
  <button class="icon-btn menu-btn" aria-label="Open navigation" data-action="menu">☰</button>
  <a class="brand" href="{rel}index.html"><span class="brand-mark" aria-hidden="true"></span>CS Notes</a>
  <nav class="tabs" aria-label="Subjects">{tabs}</nav>
  <button class="search-btn" data-action="search"><span>Search</span><kbd>⌘K</kbd></button>
  <button class="icon-btn" aria-label="Toggle dark mode" data-action="theme">◐</button>
</header>
{main}
<div class="palette" hidden><div class="palette-box" role="dialog" aria-label="Search">
  <input class="palette-input" placeholder="Search {TOTAL} pages…" autocomplete="off" spellcheck="false">
  <ul class="palette-list" role="listbox"></ul>
  <p class="palette-hint"><kbd>↑</kbd><kbd>↓</kbd> to move · <kbd>Enter</kbd> to open · <kbd>Esc</kbd> to close</p>
</div></div>
<script src="{rel}assets/data.js"></script>
<script src="{rel}assets/app.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/sql.min.js"></script>
<script>document.querySelectorAll('pre code:not(.language-mermaid)').forEach(function(b){{hljs.highlightElement(b)}});</script>
<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
const dark = document.documentElement.dataset.theme === "dark" || (!document.documentElement.dataset.theme && matchMedia("(prefers-color-scheme: dark)").matches);
mermaid.initialize({{ startOnLoad: true, theme: dark ? "dark" : "neutral", fontFamily: "IBM Plex Sans" }});
</script>
</body></html>"""


def topic_page(p):
    rel, m, section = '../', p['meta'], p['section']
    content = mermaid(link_wikis(render_md(clean_body(p['body'])), rel, section))
    seq = ordered(section); i = seq.index(p)
    num = m.get('order') or m.get('number')
    where = f"Module {m['module']} · {html.escape(m.get('module_name', ''))}" if m.get('module') else f"Problem {num}"
    diff = m.get('difficulty', '')
    tags = []
    if diff: tags.append(f'<span class="diff {diff.lower()}">{diff}</span>')
    if m.get('kind') == 'practice': tags.append('<span class="tag">Practice</span>')
    if section == 'problems' and isinstance(m.get('topics'), list): tags += [f'<span class="tag">{html.escape(t)}</span>' for t in m['topics']]
    def card(q, label):
        if not q: return '<span></span>'
        return f'<a class="pn {label.lower()}" href="{rel}{q["path"]}"><small>{label}</small><span>{html.escape(q["meta"].get("title", ""))}</span></a>'
    main = f"""<div class="shell">
<aside class="sidebar" aria-label="{NAME[section]} contents"></aside>
<main class="article">
  <p class="eyebrow"><a href="{rel}{section}/{INDEX[section]}.html">{NAME[section]}</a><span>/</span>{where}</p>
  <h1>{html.escape(m.get('title', ''))}</h1>
  <div class="meta">{''.join(tags)}<label class="done-toggle"><input type="checkbox" class="done" data-page="{p['path']}"><span>Mark as done</span></label></div>
  <article class="prose">{content}</article>
  <nav class="prevnext" aria-label="Previous and next">{card(seq[i - 1] if i else None, 'Previous')}{card(seq[i + 1] if i + 1 < len(seq) else None, 'Next')}</nav>
</main>
<aside class="toc" aria-label="On this page"><p class="toc-title">On this page</p><ol></ol></aside>
</div>"""
    return shell(m.get('title', ''), rel, section, main)


def course_page(section):
    rel = '../'
    items = ordered(section)
    lessons = sum(1 for p in items if p['meta'].get('kind') != 'practice')
    practice = len(items) - lessons
    count = f"{lessons} lessons · {practice} practice" if practice else f"{len(items)} {'problems' if section == 'problems' else 'topics'}"
    mods = []
    for label, ps in groups(section):
        rows = ''.join(
            f'<li><a href="{rel}{p["path"]}"><span class="num">{p["meta"].get("order") or p["meta"].get("number")}</span>'
            f'<span class="t">{html.escape(p["meta"].get("title", ""))}</span>'
            + ('<span class="tag">Practice</span>' if p['meta'].get('kind') == 'practice' else '')
            + (f'<span class="diff {p["meta"]["difficulty"].lower()}">{p["meta"]["difficulty"]}</span>' if p['meta'].get('difficulty') else '<span></span>')
            + f'</a><input type="checkbox" class="done" data-page="{p["path"]}" aria-label="Done"></li>' for p in ps)
        mods.append(f'<section class="module"><h2>{html.escape(label)}<span class="mod-count" data-pages="{",".join(p["path"] for p in ps)}"></span></h2><ol class="rows">{rows}</ol></section>')
    main = f"""<main class="course">
  <section class="course-hero">
    <p class="eyebrow">{count}</p>
    <h1>{NAME[section]}</h1>
    <p class="lede">{BLURB[section]}</p>
    <p class="progress-line"><strong class="progress-count" data-section="{section}"></strong> done · each square is one page</p>
    <div class="map" data-section="{section}" data-grouped="1"></div>
  </section>
  {''.join(mods)}
</main>"""
    return shell(NAME[section], rel, section, main, 'course-page')


def home_page():
    blocks = ''.join(
        f'<a class="subject" href="{f}/{INDEX[f]}.html" style="--c:{COLORS[f]}"><div class="subject-head"><h2>{n}</h2>'
        f'<span class="progress-count" data-section="{f}"></span></div><p>{BLURB[f]}</p><div class="map" data-section="{f}"></div></a>'
        for f, n in SECTIONS)
    total = TOTAL
    main = f"""<main class="home">
  <section class="home-hero">
    <h1>Every topic for the interview, on one page.</h1>
    <p class="lede">{total} pages across six subjects. Each square below is one page, and it fills in when you mark it done.</p>
    <p class="progress-line"><strong class="progress-count" data-section="*"></strong> done overall</p>
  </section>
  <section class="subjects">{blocks}</section>
</main>"""
    return shell('Home', '', None, main, 'home-page')


# ---- build ----
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, 'assets'))
for f in os.listdir(os.path.join(ROOT, 'assets')):
    shutil.copy(os.path.join(ROOT, 'assets', f), os.path.join(OUT, 'assets', f))
tools = os.path.dirname(os.path.abspath(__file__))
for f in ('style.css', 'app.js'):
    shutil.copy(os.path.join(tools, f), os.path.join(OUT, 'assets', f))

for folder, _ in SECTIONS:
    os.makedirs(os.path.join(OUT, folder), exist_ok=True)
    for p in ordered(folder):
        open(os.path.join(OUT, p['path']), 'w').write(topic_page(p))
    open(os.path.join(OUT, folder, INDEX[folder] + '.html'), 'w').write(course_page(folder))
open(os.path.join(OUT, 'index.html'), 'w').write(home_page())

data = {'sections': [{'key': f, 'name': n, 'color': COLORS[f], 'index': f'{f}/{INDEX[f]}.html',
                      'groups': [{'name': label, 'items': [{'u': p['path'], 't': p['meta'].get('title', ''),
                                                            'd': p['meta'].get('difficulty', ''), 'k': p['meta'].get('kind', '')} for p in ps]}
                                 for label, ps in groups(f)]} for f, n in SECTIONS],
        'defaults': [p['path'] for p in pages.values() if p['meta'].get('status', 'todo') != 'todo']}
open(os.path.join(OUT, 'assets', 'data.js'), 'w').write('window.NOTES = ' + json.dumps(data, separators=(',', ':')) + ';\n')
open(os.path.join(OUT, '.nojekyll'), 'w').close()  # serve files as-is, no Jekyll processing
print(f'built {TOTAL} topic pages + {len(SECTIONS)} course pages + home into {OUT}')
