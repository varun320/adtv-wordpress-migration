// RevealOnScroll — IntersectionObserver blur-fade with sibling stagger.
// Honors prefers-reduced-motion.
(function () {
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const targets = document.querySelectorAll('.adtv-reveal');
  if (!targets.length) return;

  if (reduceMotion || !('IntersectionObserver' in window)) {
    targets.forEach((el) => el.classList.add('is-revealed'));
    return;
  }

  const STAGGER_MS = 60;

  const groups = new Map();
  targets.forEach((el) => {
    const groupKey = el.closest('[data-reveal-group]') || el.parentElement || document.body;
    if (!groups.has(groupKey)) groups.set(groupKey, []);
    groups.get(groupKey).push(el);
  });

  groups.forEach((nodes) => {
    nodes.forEach((el, idx) => {
      el.style.setProperty('--reveal-delay', `${idx * STAGGER_MS}ms`);
    });
  });

  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-revealed');
          io.unobserve(entry.target);
        }
      });
    },
    { rootMargin: '0px 0px -8% 0px', threshold: 0.05 }
  );

  targets.forEach((el) => io.observe(el));
})();
