(function () {
  'use strict';

  var header = document.getElementById('siteHeader');
  var navToggle = document.getElementById('navToggle');
  var nav = document.getElementById('nav');
  var navClose = document.getElementById('navClose');
  var navBackdrop = document.getElementById('navBackdrop');

  function closeNav() {
    if (!nav || !navToggle) return;
    nav.classList.remove('open');
    navToggle.classList.remove('open');
    navToggle.setAttribute('aria-expanded', 'false');
    if (navBackdrop) navBackdrop.classList.remove('show');
    document.body.style.overflow = '';
  }

  if (navToggle && nav) {
    navToggle.addEventListener('click', function () {
      var isOpen = nav.classList.toggle('open');
      navToggle.classList.toggle('open', isOpen);
      navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      if (navBackdrop) navBackdrop.classList.toggle('show', isOpen);
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });
    nav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', closeNav);
    });
  }

  if (navClose) {
    navClose.addEventListener('click', closeNav);
  }

  if (navBackdrop) {
    navBackdrop.addEventListener('click', closeNav);
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeNav();
  });

  window.addEventListener('resize', function () {
    if (window.innerWidth > 720) closeNav();
  });

  if (header) {
    var onScroll = function () {
      header.classList.toggle('scrolled', window.scrollY > 10);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  var reservasiForm = document.getElementById('reservasiForm');
  if (reservasiForm) {
    reservasiForm.addEventListener('submit', function (e) {
      var name = reservasiForm.elements.name.value.trim();
      var phone = reservasiForm.elements.phone.value.trim();
      if (!name || !phone) {
        e.preventDefault();
        window.alert('Nama dan Nomor WhatsApp wajib diisi.');
        (name ? reservasiForm.elements.phone : reservasiForm.elements.name).focus();
        return;
      }
      e.preventDefault();
      var email = reservasiForm.elements.email.value.trim();
      var service = reservasiForm.elements.service.value.trim();
      var message = reservasiForm.elements.message.value.trim();
      var text = 'Halo Griya Sehat Al Mubarok, saya ingin reservasi.\n\n'
        + 'Nama: ' + name + '\n'
        + 'No. WhatsApp: ' + phone + '\n'
        + 'Email: ' + (email || '-') + '\n'
        + 'Layanan: ' + (service || '-') + '\n'
        + 'Pesan/Jadwal: ' + (message || '-');
      var wa = 'https://wa.me/' + (reservasiForm.dataset.wa || '6285717615211')
        + '?text=' + encodeURIComponent(text);
      window.open(wa, '_blank', 'noopener');
      reservasiForm.reset();
    });
  }

  var revealEls = document.querySelectorAll('.reveal');
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (!('IntersectionObserver' in window) || reduceMotion || !revealEls.length) {
    revealEls.forEach(function (el) { el.classList.add('visible'); });
  } else {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });

    revealEls.forEach(function (el) { observer.observe(el); });

    // Safety net: never leave content invisible if the observer misbehaves.
    setTimeout(function () {
      revealEls.forEach(function (el) { el.classList.add('visible'); });
    }, 1500);
  }
})();
