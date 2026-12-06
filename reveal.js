// Sections fade and rise into view as they scroll in.
// The hidden start state only applies once <html> has .js-reveal, which the
// <head> script sets only for real visitors who allow motion (not for crawlers,
// automated browsers or reduced-motion users). If this file never runs, the
// <head> script drops .js-reveal on load, so content is never left hidden.
(function () {
  const root = document.documentElement;
  window.revealReady = true;
  if (!root.classList.contains('js-reveal')) return;

  const sections = document.querySelectorAll('[data-reveal]');
  const show = (el) => el.classList.add('is-revealed');
  const showAll = () => sections.forEach(show);

  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      show(entry.target);
      io.unobserve(entry.target);
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0 });
  sections.forEach((el) => io.observe(el));

  // Keyboard focus, find-in-page and screen-reader cursors can land inside a
  // section before it scrolls far enough to trigger: show it straight away.
  document.addEventListener('focusin', (e) => {
    const section = e.target.closest && e.target.closest('[data-reveal]');
    if (section) show(section);
  });

  // Printing or saving as PDF shows everything.
  window.addEventListener('beforeprint', showAll);
})();
