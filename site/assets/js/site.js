{
  const hdr = document.querySelector('.hdr');
  const burger = document.querySelector('.burger');
  const callbar = document.querySelector('.callbar');
  const onScroll = () => {
    const y = window.scrollY;
    hdr && hdr.classList.toggle('solid', y > 40 || !document.querySelector('.hero,.phero'));
    callbar && callbar.classList.toggle('show', y > 500);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, {passive: true});

  if (burger) burger.addEventListener('click', () => {
    const open = hdr.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
  });
  document.querySelectorAll('.dd > .navbtn').forEach(b => b.addEventListener('click', () => {
    const dd = b.parentElement, open = dd.classList.toggle('open');
    b.setAttribute('aria-expanded', open);
  }));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { document.querySelectorAll('.dd.open').forEach(d => d.classList.remove('open')); }
  });

  // hero film: pick a source for the screen, respect reduced motion and save-data
  const vid = document.querySelector('.hero video');
  const tog = document.querySelector('.vid-toggle');
  if (vid) {
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const saveData = navigator.connection && navigator.connection.saveData;
    const small = matchMedia('(max-width: 760px)').matches;
    if (!reduce && !saveData) {
      const srcs = small
        ? [['assets/video/hero-mobile.mp4', 'video/mp4']]
        : [['assets/video/hero.webm', 'video/webm'], ['assets/video/hero.mp4', 'video/mp4']];
      for (const [src, type] of srcs) {
        const s = document.createElement('source');
        s.src = vid.dataset.base + src; s.type = type; vid.appendChild(s);
      }
      vid.load();
      const p = vid.play(); if (p && p.catch) p.catch(() => {});
    } else if (tog) {
      tog.hidden = true;
    }
    const icons = {pause: '<svg viewBox="0 0 16 16" fill="currentColor"><rect x="3" y="2" width="3.5" height="12"/><rect x="9.5" y="2" width="3.5" height="12"/></svg>',
                   play: '<svg viewBox="0 0 16 16" fill="currentColor"><path d="M4 2l10 6-10 6z"/></svg>'};
    let wantPlay = !(reduce || saveData);
    if (tog) {
      tog.innerHTML = icons.pause;
      tog.addEventListener('click', () => {
        if (vid.paused) { wantPlay = true; vid.play(); tog.innerHTML = icons.pause; tog.setAttribute('aria-label', 'Pause background video'); }
        else { wantPlay = false; vid.pause(); tog.innerHTML = icons.play; tog.setAttribute('aria-label', 'Play background video'); }
      });
    }
    // stop decoding when the hero is off screen
    const vio = new IntersectionObserver(([en]) => {
      if (!vid.currentSrc) return;
      if (!en.isIntersecting) vid.pause();
      else if (wantPlay) vid.play().catch(() => {});
    });
    vio.observe(vid);
  }

  // courses settling into place
  const rvs = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    const rio = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('in'); rio.unobserve(en.target); }
    }), {rootMargin: '0px 0px -8% 0px'});
    rvs.forEach(el => rio.observe(el));
  } else rvs.forEach(el => el.classList.add('in'));

  // before / after
  document.querySelectorAll('.ba').forEach(ba => {
    const r = ba.querySelector('input');
    const set = () => ba.style.setProperty('--x', r.value + '%');
    r.addEventListener('input', set); set();
  });

  // gallery prev/next + arrow keys
  document.querySelectorAll('[data-gal]').forEach(nav => {
    const g = document.getElementById(nav.dataset.gal);
    const go = d => g.scrollBy({left: d * (g.querySelector('figure').offsetWidth + 18), behavior: 'smooth'});
    nav.querySelector('.prev').addEventListener('click', () => go(-1));
    nav.querySelector('.next').addEventListener('click', () => go(1));
    g.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(-1); if (e.key === 'ArrowRight') go(1); });
  });

  // inspection request form
  document.querySelectorAll('form[data-endpoint]').forEach(f => {
    const st = f.querySelector('.form-status');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const ep = f.dataset.endpoint;
      const show = msg => { st.textContent = msg; st.classList.add('show'); };
      if (!f.reportValidity()) return;
      if (!ep) { show('Online requests are not connected yet. Please call ' + f.dataset.phone + ' and we will book your inspection.'); return; }
      try {
        const res = await fetch(ep, {method: 'POST', body: new FormData(f), headers: {Accept: 'application/json'}});
        if (!res.ok) throw new Error(res.status);
        f.reset();
        show('Thank you. Your request is in. We reply within one business day, usually much sooner.');
      } catch (err) {
        show('That did not go through. Please call ' + f.dataset.phone + ' instead.');
      }
    });
  });

  const y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();
}
