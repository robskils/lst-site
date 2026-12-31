// Lisbon Sintra Tours - the mobile menu. No libraries, same behaviour as the
// other two sites in the group.
(() => {
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('m-nav');
  if (!btn || !nav) return;
  const words = btn.textContent;
  const set = open => {
    nav.classList.toggle('is-open', open);
    document.body.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open);
    btn.textContent = open ? (btn.dataset.close || 'Close') : words;
  };
  btn.addEventListener('click', () => set(!nav.classList.contains('is-open')));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('is-open')) { set(false); btn.focus(); }
  });
  matchMedia('(min-width: 1081px)').addEventListener('change', e => { if (e.matches) set(false); });
})();

// Language menu: a <details>, so it opens without this. This only closes it.
(() => {
  const lang = document.querySelector('.site-head .lang');
  if (!lang) return;
  document.addEventListener('click', e => { if (!lang.contains(e.target)) lang.open = false; });
  lang.addEventListener('focusout', e => { if (e.relatedTarget && !lang.contains(e.relatedTarget)) lang.open = false; });
  // Heard on the way down, so Escape shuts this and leaves an open phone menu open.
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && lang.open) { e.stopPropagation(); lang.open = false; lang.querySelector('summary').focus(); }
  }, true);
})();
