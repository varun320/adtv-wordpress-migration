// EditorialHeader — sticky shadow on scroll, mobile drawer toggle.
(function () {
  const header = document.querySelector('[data-e-header]');
  const drawer = document.querySelector('[data-e-drawer]');
  const openBtn = document.querySelector('[data-e-drawer-open]');
  const closeBtn = document.querySelector('[data-e-drawer-close]');

  if (header) {
    const onScroll = () => {
      header.classList.toggle('is-scrolled', window.scrollY > 4);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  if (!drawer || !openBtn) return;

  const open = () => {
    drawer.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  };
  const close = () => {
    drawer.classList.remove('is-open');
    document.body.style.overflow = '';
  };

  openBtn.addEventListener('click', open);
  closeBtn?.addEventListener('click', close);
  drawer.addEventListener('click', (e) => {
    if (e.target === drawer) close();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && drawer.classList.contains('is-open')) close();
  });
  drawer.querySelectorAll('a').forEach((a) => a.addEventListener('click', close));
})();
