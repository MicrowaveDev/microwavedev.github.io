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

// Keep the full-size image link usable without dialog support or JavaScript.
const imageDialog = document.getElementById('image-preview');
if (imageDialog && typeof imageDialog.showModal === 'function') {
  const previewImage = imageDialog.querySelector('.image-dialog-image');
  const originalLink = imageDialog.querySelector('.image-dialog-original');
  let previewOpener;
  let backdropPress = false;

  document.querySelectorAll('[data-image-preview]').forEach((link) => {
    link.addEventListener('click', (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      previewOpener = link;
      previewImage.src = link.href;
      previewImage.alt = link.querySelector('img').alt;
      originalLink.href = link.href;
      imageDialog.showModal();
      document.documentElement.classList.add('image-viewer-open');
    });
  });

  imageDialog.querySelector('.image-dialog-close').addEventListener('click', () => imageDialog.close());
  const isBackdrop = (event) => {
    const rect = imageDialog.getBoundingClientRect();
    return event.target === imageDialog && (
      event.clientX < rect.left || event.clientX > rect.right ||
      event.clientY < rect.top || event.clientY > rect.bottom
    );
  };
  imageDialog.addEventListener('pointerdown', (event) => { backdropPress = isBackdrop(event); });
  imageDialog.addEventListener('click', (event) => {
    if (backdropPress && isBackdrop(event)) imageDialog.close();
    backdropPress = false;
  });
  imageDialog.addEventListener('close', () => {
    document.documentElement.classList.remove('image-viewer-open');
    previewOpener?.focus({ preventScroll: true });
  });
}
