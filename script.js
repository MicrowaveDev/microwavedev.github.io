document.getElementById('year').textContent = new Date().getFullYear();

// Both projects remain readable without JavaScript; enhance them into a manual carousel.
document.querySelectorAll('[data-project-carousel]').forEach((carousel) => {
  const slides = [...carousel.querySelectorAll('.project-slide')];
  const selectors = [...carousel.querySelectorAll('[data-project-select]')];
  const stage = carousel.querySelector('.project-slides');
  const count = carousel.querySelector('.project-count');
  const status = carousel.querySelector('[data-project-status]');
  let current = 0;
  let gesture;
  let suppressClick = false;

  const selectProject = (index, announce = true) => {
    current = (index + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      const active = i === current;
      if (!active && slide.contains(document.activeElement)) selectors[current].focus({ preventScroll: true });
      slide.classList.toggle('is-inactive', !active);
      slide.inert = !active;
      slide.setAttribute('aria-hidden', String(!active));
      selectors[i].setAttribute('aria-pressed', String(active));
    });
    count.textContent = `${current + 1} / ${slides.length}`;
    if (announce) status.textContent = `Project ${current + 1} of ${slides.length}: ${slides[current].querySelector('h4').textContent}`;
  };

  carousel.classList.add('is-enhanced');
  carousel.setAttribute('aria-roledescription', 'carousel');
  carousel.querySelector('.project-controls').hidden = false;
  carousel.querySelector('.project-picker').hidden = false;
  selectors.forEach((button, index) => button.addEventListener('click', () => selectProject(index)));
  carousel.querySelector('[data-project-prev]').addEventListener('click', () => selectProject(current - 1));
  carousel.querySelector('[data-project-next]').addEventListener('click', () => selectProject(current + 1));

  carousel.addEventListener('keydown', (event) => {
    if (!event.target.closest('.project-controls, .project-picker') || event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    selectProject(current + (event.key === 'ArrowRight' ? 1 : -1));
  });

  stage.addEventListener('pointerdown', (event) => {
    suppressClick = false;
    gesture = event.isPrimary && event.pointerType === 'touch'
      ? { x: event.clientX, y: event.clientY, id: event.pointerId } : null;
  }, { passive: true });
  stage.addEventListener('pointerup', (event) => {
    if (!gesture || event.pointerId !== gesture.id) return;
    const dx = event.clientX - gesture.x;
    const dy = event.clientY - gesture.y;
    gesture = null;
    if (Math.abs(dx) < 60 || Math.abs(dx) < Math.abs(dy) * 1.5) return;
    suppressClick = true;
    selectProject(current + (dx < 0 ? 1 : -1));
  }, { passive: true });
  stage.addEventListener('pointercancel', () => { gesture = null; });
  stage.addEventListener('click', (event) => {
    if (!suppressClick) return;
    event.preventDefault();
    event.stopPropagation();
    suppressClick = false;
  }, true);

  const followProjectHash = (announce = false) => {
    const index = slides.findIndex((slide) => `#${slide.id}` === window.location.hash);
    if (index >= 0) selectProject(index, announce);
  };
  selectProject(0, false);
  followProjectHash();
  window.addEventListener('hashchange', () => followProjectHash(true));
  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    const index = slides.findIndex((slide) => `#${slide.id}` === link.getAttribute('href'));
    if (index >= 0) link.addEventListener('click', () => selectProject(index));
  });
  window.addEventListener('beforeprint', () => slides.forEach((slide) => {
    slide.inert = false;
    slide.removeAttribute('aria-hidden');
  }));
  window.addEventListener('afterprint', () => selectProject(current, false));
});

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
    '.section-heading, .career-item, .current-header, .case, .personal-projects, .contact'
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
  const previewTitle = imageDialog.querySelector('#image-preview-title');
  let previewOpener;
  let backdropPress = false;

  document.querySelectorAll('[data-image-preview]').forEach((link) => {
    link.addEventListener('click', (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      previewOpener = link;
      previewImage.src = link.href;
      previewImage.alt = link.querySelector('img').alt;
      previewTitle.textContent = link.dataset.previewTitle || 'Project screenshot';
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
