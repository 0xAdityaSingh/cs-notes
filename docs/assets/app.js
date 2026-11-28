// CS Notes site behaviour: sidebar, on-this-page, syllabus maps, progress (per browser), search palette, theme, copy.
(function () {
  const NOTES = window.NOTES || { sections: [], defaults: [] };
  const body = document.body;
  const root = body.dataset.root || '';
  const current = body.dataset.section;
  const here = location.pathname.split('/').slice(-2).join('/');
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // ---- progress (localStorage may be unavailable: fall back to defaults) ----
  const KEY = 'cs-notes:done:';
  const defaults = new Set(NOTES.defaults);
  const isDone = (page) => {
    try { const v = localStorage.getItem(KEY + page); if (v !== null) return v === '1'; } catch (e) {}
    return defaults.has(page);
  };
  const setDone = (page, on) => { try { localStorage.setItem(KEY + page, on ? '1' : '0'); } catch (e) {} };
  const pagesOf = (key) => {
    const secs = key === '*' ? NOTES.sections : NOTES.sections.filter((s) => s.key === key);
    return secs.flatMap((s) => s.groups.flatMap((g) => g.items.map((i) => i.u)));
  };

  // ---- syllabus maps ----
  function drawMaps() {
    let i = 0;
    document.querySelectorAll('.map').forEach((el) => {
      const sec = NOTES.sections.find((s) => s.key === el.dataset.section);
      if (!sec) return;
      const sq = (it) => `<a class="sq${isDone(it.u) ? ' done' : ''}" style="--i:${i++}" href="${root}${it.u}" title="${esc(it.t)}" aria-label="${esc(it.t)}"></a>`;
      if (el.dataset.grouped) {
        el.innerHTML = sec.groups.map((g) => `<div class="map-row"><span title="${esc(g.name)}">${esc(g.name)}</span><div class="cells">${g.items.map(sq).join('')}</div></div>`).join('');
      } else {
        el.innerHTML = sec.groups.map((g) => g.items.map(sq).join('')).join('<span class="gap"></span>');
      }
    });
  }

  function refreshCounts() {
    document.querySelectorAll('.progress-count').forEach((el) => {
      const list = pagesOf(el.dataset.section);
      el.textContent = `${list.filter(isDone).length} / ${list.length}`;
    });
    document.querySelectorAll('.mod-count').forEach((el) => {
      const list = el.dataset.pages.split(',');
      el.textContent = `${list.filter(isDone).length} / ${list.length} done`;
    });
    document.querySelectorAll('.map .sq').forEach((a) => a.classList.toggle('done', isDone(a.getAttribute('href').slice(root.length))));
    document.querySelectorAll('.side-group a[data-page]').forEach((a) => a.classList.toggle('is-done', isDone(a.dataset.page)));
  }

  // ---- sidebar (topic pages get the course outline; every page gets it as the mobile drawer) ----
  let side = document.querySelector('.sidebar');
  if (!side) { side = document.createElement('aside'); side.className = 'sidebar drawer-only'; side.setAttribute('aria-label', 'Navigation'); body.appendChild(side); }
  const sec = NOTES.sections.find((s) => s.key === current);
  const subjects = `<nav class="side-subjects">${NOTES.sections.map((s) => `<a href="${root}${s.index}" style="--c:${s.color}">${esc(s.name)}</a>`).join('')}</nav>`;
  side.innerHTML = subjects + (sec ? `<a class="side-course" href="${root}${sec.index}">${esc(sec.name)}</a>` + sec.groups.map((g) => {
    const open = g.items.some((it) => it.u === here);
    return `<details class="side-group"${open ? ' open' : ''}><summary>${esc(g.name)}</summary><ol>${g.items.map((it) =>
      `<li><a href="${root}${it.u}" data-page="${it.u}"${it.u === here ? ' aria-current="page"' : ''}>${esc(it.t)}</a></li>`).join('')}</ol></details>`;
  }).join('') : '');
  const cur = side.querySelector('[aria-current]');
  if (cur) cur.scrollIntoView({ block: 'center' });

  // ---- done checkboxes ----
  document.querySelectorAll('input.done').forEach((box) => {
    box.checked = isDone(box.dataset.page);
    box.addEventListener('change', () => { setDone(box.dataset.page, box.checked); refreshCounts(); });
  });
  drawMaps();
  refreshCounts();

  // ---- on this page ----
  const toc = document.querySelector('.toc ol');
  const heads = [...document.querySelectorAll('.prose h2')];
  if (toc) {
    if (heads.length < 2) document.querySelector('.toc').style.visibility = 'hidden';
    heads.forEach((h, n) => {
      h.id = h.id || 'h-' + n + '-' + h.textContent.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      toc.insertAdjacentHTML('beforeend', `<li><a href="#${h.id}">${esc(h.textContent)}</a></li>`);
    });
    const links = [...toc.querySelectorAll('a')];
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        links.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === '#' + e.target.id));
      });
    }, { rootMargin: '-60px 0px -70% 0px' });
    heads.forEach((h) => spy.observe(h));
  }

  // ---- copy buttons ----
  document.querySelectorAll('.prose pre:not(.mermaid)').forEach((pre) => {
    const b = document.createElement('button');
    b.className = 'copy-btn'; b.type = 'button'; b.textContent = 'Copy';
    b.addEventListener('click', () => {
      navigator.clipboard.writeText(pre.innerText.replace(/\nCopy$/, '')).then(() => { b.textContent = 'Copied'; setTimeout(() => (b.textContent = 'Copy'), 1200); });
    });
    pre.appendChild(b);
  });

  // ---- search palette ----
  const all = NOTES.sections.flatMap((s) => s.groups.flatMap((g) => g.items.map((it) => ({ ...it, s: s.name, c: s.color }))));
  const pal = document.querySelector('.palette');
  const input = pal.querySelector('.palette-input');
  const list = pal.querySelector('.palette-list');
  let hits = [], sel = 0;
  function draw() {
    list.innerHTML = hits.map((h, n) => `<li><a href="${root}${h.u}" class="${n === sel ? 'sel' : ''}" style="--sc:${h.c}"><span>${esc(h.t)}</span><small>${esc(h.s)}</small></a></li>`).join('');
    const s = list.querySelector('.sel'); if (s) s.scrollIntoView({ block: 'nearest' });
  }
  function search() {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    hits = words.length ? all.filter((p) => words.every((w) => (p.t + ' ' + p.s).toLowerCase().includes(w))).slice(0, 40) : [];
    if (words.length && !hits.length) list.innerHTML = '<li class="none" style="padding:14px;color:var(--ink-3)">No page titles match. Try fewer words.</li>';
    else { sel = 0; draw(); }
  }
  const openPal = () => { pal.hidden = false; input.value = ''; hits = []; draw(); input.focus(); };
  const closePal = () => { pal.hidden = true; };
  input.addEventListener('input', search);
  input.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') { sel = Math.min(sel + 1, hits.length - 1); draw(); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { sel = Math.max(sel - 1, 0); draw(); e.preventDefault(); }
    else if (e.key === 'Enter' && hits[sel]) location.href = root + hits[sel].u;
  });
  pal.addEventListener('click', (e) => { if (e.target === pal) closePal(); });
  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); pal.hidden ? openPal() : closePal(); }
    else if (e.key === '/' && pal.hidden && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); openPal(); }
    else if (e.key === 'Escape') { closePal(); body.classList.remove('nav-open'); }
  });

  // ---- buttons: search, theme, mobile menu ----
  document.addEventListener('click', (e) => {
    const act = e.target.closest('[data-action]');
    if (!act) { if (body.classList.contains('nav-open') && !e.target.closest('.sidebar')) body.classList.remove('nav-open'); return; }
    const a = act.dataset.action;
    if (a === 'search') openPal();
    if (a === 'menu') body.classList.toggle('nav-open');
    if (a === 'theme') {
      const el = document.documentElement;
      const dark = el.dataset.theme ? el.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
      el.dataset.theme = dark ? 'light' : 'dark';
      try { localStorage.setItem('cs-notes:theme', el.dataset.theme); } catch (e) {}
      if (document.querySelector('pre.mermaid')) location.reload();  // diagrams pick their palette at render time
    }
  });
})();
