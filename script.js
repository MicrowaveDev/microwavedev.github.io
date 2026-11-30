document.getElementById('year').textContent = new Date().getFullYear();

// Progressive enhancement: content stays visible without JavaScript or observer support.
const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');

if ('IntersectionObserver' in window && !motionPreference.matches) {
  const reveal = (element) => {
    element.classList.add('is-revealed');
    observer.unobserve(element);
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) reveal(entry.target);
    });
  }, { rootMargin: '0px 0px -32px 0px', threshold: 0 });

  const blocks = document.querySelectorAll(
    '.section-heading, .career-item, .current-header, .case, .open-source, .contact'
  );

  blocks.forEach((element) => {
    // Keep the first screen and restored scroll position immediately readable.
    if (element.getBoundingClientRect().top < window.innerHeight) return;
    element.classList.add('reveal-on-scroll');
    observer.observe(element);
  });

  document.addEventListener('focusin', (event) => {
    const block = event.target.closest('.reveal-on-scroll');
    if (block) reveal(block);
  });

  motionPreference.addEventListener('change', (event) => {
    if (!event.matches) return;
    blocks.forEach((element) => element.classList.add('is-revealed'));
    observer.disconnect();
  });
}
