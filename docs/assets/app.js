// Per-browser progress ("done" checkboxes) and title search. Storage may be unavailable (private mode): fail soft.
(function () {
  const root = document.body.dataset.root || '';
  const KEY = 'cs-notes:done:';
  const defaults = new Set(window.DONE_DEFAULTS || []);
  const get = (page) => {
    try { const v = localStorage.getItem(KEY + page); if (v !== null) return v === '1'; } catch (e) {}
    return defaults.has(page);
  };
  const set = (page, on) => { try { localStorage.setItem(KEY + page, on ? '1' : '0'); } catch (e) {} };

  function refreshSummaries() {
    document.querySelectorAll('.progress-summary').forEach((el) => {
      const list = (window.SECTIONS || {})[el.dataset.section] || [];
      const done = list.filter(get).length;
      el.textContent = `${done} / ${list.length} done`;
    });
  }
  document.querySelectorAll('input.done').forEach((box) => {
    box.checked = get(box.dataset.page);
    box.addEventListener('change', () => { set(box.dataset.page, box.checked); refreshSummaries(); });
  });
  refreshSummaries();

  const q = document.getElementById('q'), results = document.getElementById('results');
  if (!q) return;
  q.addEventListener('input', () => {
    const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) { results.style.display = 'none'; return; }
    const hits = (window.SEARCH || []).filter((p) => words.every((w) => p.t.toLowerCase().includes(w))).slice(0, 15);
    results.innerHTML = hits.length
      ? hits.map((p) => `<a href="${root}${p.u}">${p.t.replace(/</g, '&lt;')}<small>${p.s}</small></a>`).join('')
      : '<a>No matches</a>';
    results.style.display = 'block';
  });
  document.addEventListener('click', (e) => { if (!e.target.closest('.search')) results.style.display = 'none'; });
})();
