# CS Notes

Interview-prep notes, written as an Obsidian vault and also built as a static HTML site.

| Section | Pages |
|---|---|
| DSA Problems | 50 problems (statement, examples, hints, brute force + optimal C++) |
| Operating Systems | 156 topics |
| Computer Networks | 144 topics |
| Low-Level Design | 71 topics (SOLID, design patterns, 13 interview problems with C++) |
| DBMS | 148 lessons + 91 SQL practice problems |
| OOPs | 20 lessons + 13 practice exercises (Java + C++) |

## Read it

- **Online:** https://0xadityasingh.github.io/cs-notes/ (GitHub Pages, served from `docs/`).
- **Offline:** open `docs/index.html` from a clone. Diagrams and code highlighting load from a CDN, so you need to be online for those. "Mark as done" progress is saved in your browser.
- **In Obsidian:** open this folder as a vault and start from `Home.md`.

## Rebuild the site after editing notes

```bash
pip install markdown
python3 tools/build_site.py   # writes docs/
git add -A && git commit -m "Update notes" && git push   # Pages redeploys automatically
```
