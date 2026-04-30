// FAQAccordion — single-open behavior per group.
(function () {
  const faqGroups = document.querySelectorAll('[data-e-faq]');
  faqGroups.forEach((group) => {
    const items = group.querySelectorAll('.e-faq__item');
    items.forEach((item) => {
      const trigger = item.querySelector('.e-faq__trigger');
      if (!trigger) return;
      trigger.setAttribute('aria-expanded', 'false');
      trigger.addEventListener('click', () => {
        const open = item.classList.toggle('is-open');
        trigger.setAttribute('aria-expanded', open ? 'true' : 'false');
        if (open && group.dataset.eFaq === 'single') {
          items.forEach((other) => {
            if (other !== item) {
              other.classList.remove('is-open');
              other.querySelector('.e-faq__trigger')?.setAttribute('aria-expanded', 'false');
            }
          });
        }
      });
    });
  });
})();
