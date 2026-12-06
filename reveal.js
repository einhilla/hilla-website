// Sections fade and rise into view as they scroll in.
// The hidden start state only applies once <html> has .js-reveal (set in the
// <head> when motion is allowed), so without JS or with reduced motion
// everything is simply visible.
(function () {
  const root = document.documentElement;
  if (!root.classList.contains('js-reveal')) return;

  const sections = document.querySelectorAll('[data-reveal]');
  const show = (el) => el.classList.add('is-revealed');

  if (!('IntersectionObserver' in window)) {
    sections.forEach(show);
    return;
  }

  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      show(entry.target);
      io.unobserve(entry.target);
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0 });

  sections.forEach((el) => io.observe(el));
})();
