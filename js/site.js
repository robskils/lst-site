// Lisbon Sintra Tours - the mobile menu. No libraries, same behaviour as the
// other two sites in the group.
(() => {
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('m-nav');
  if (!btn || !nav) return;
  const set = open => {
    nav.classList.toggle('is-open', open);
    document.body.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', open);
    btn.textContent = open ? 'Close' : 'Menu';
  };
  btn.addEventListener('click', () => set(!nav.classList.contains('is-open')));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('is-open')) { set(false); btn.focus(); }
  });
  matchMedia('(min-width: 1081px)').addEventListener('change', e => { if (e.matches) set(false); });
})();
