{
  const hdr = document.querySelector('.hdr');
  const burger = document.querySelector('.burger');
  const callbar = document.querySelector('.callbar');
  const onScroll = () => {
    const y = window.scrollY;
    callbar && callbar.classList.toggle('show', y > 500);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, {passive: true});

  // Coupons end on their date even if the site hasn't been rebuilt since.
  document.querySelectorAll('[data-offer-end]').forEach(s => { if (new Date() > new Date(s.dataset.offerEnd + 'T23:59:59')) s.hidden = true; });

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

  // A coupon opened from the home page (?code=THANKS10) rides along with the inspection request. Known codes only.
  const cp = document.getElementById('f-coupon');
  if (cp) {
    const code = (new URLSearchParams(location.search).get('code') || '').toUpperCase();
    const codes = JSON.parse(cp.dataset.codes || '{}');
    if (Object.hasOwn(codes, code) && new Date() <= new Date(cp.dataset.end + 'T23:59:59')) {
      cp.value = cp.defaultValue = code;
      const n = document.getElementById('f-coupon-note');
      n.textContent = 'Coupon ' + code + ' is on your request: ' + codes[code] + '.';
      n.hidden = false;
    }
  }

  // Preferred visit day: the next weekdays from tomorrow, skipping New Year's Day, July 4 and Christmas. We confirm the time.
  document.querySelectorAll('select[data-days]').forEach(sel => {
    const d = new Date(); d.setHours(12, 0, 0, 0);
    for (let n = +sel.dataset.days; n > 0;) {
      d.setDate(d.getDate() + 1);
      const md = (d.getMonth() + 1) + '-' + d.getDate();
      if (d.getDay() === 0 || d.getDay() === 6 || ['1-1', '7-4', '12-25'].includes(md)) continue;
      const o = document.createElement('option');
      o.textContent = d.toLocaleDateString('en-US', {weekday: 'short', month: 'short', day: 'numeric'});
      o.value = d.toLocaleDateString('en-US', {weekday: 'long', month: 'long', day: 'numeric', year: 'numeric'});
      sel.appendChild(o); n--;
    }
  });
  // "Reach me by email" needs an email address.
  document.querySelectorAll('form').forEach(f => {
    const em = f.querySelector('input[name=email]');
    if (em) f.addEventListener('change', e => { if (e.target.name === 'contact_pref') em.required = e.target.value === 'Email'; });
  });

  // inspection request form
  document.querySelectorAll('form[data-endpoint]').forEach(f => {
    const st = f.querySelector('.form-status');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const ep = f.dataset.endpoint;
      const show = msg => { st.textContent = msg; st.classList.add('show'); };
      if (!f.reportValidity()) return;
      if (!ep) { show('Online requests are not connected yet. Please text or call ' + f.dataset.phone + ' and we will book your inspection.'); return; }
      try {
        const res = await fetch(ep, {method: 'POST', body: new FormData(f), headers: {Accept: 'application/json'}});
        if (!res.ok) throw new Error(res.status);
        // Customer forms go on to the thank-you page, which Google Ads counts as a lead.
        if (f.dataset.thanks) { location.href = f.dataset.thanks + (cp && cp.value ? '&code=' + encodeURIComponent(cp.value) : ''); return; }
        f.reset();
        show('Thank you. Your request is in. We reply within one business day, usually much sooner.');
      } catch (err) {
        show('That did not go through. Please text ' + f.dataset.phone + ' instead.');
      }
    });
  });

  // Thank-you page: name the coupon that came with the request (known codes only).
  const tc = document.getElementById('t-code');
  if (tc) {
    const c = (new URLSearchParams(location.search).get('code') || '').toUpperCase();
    if (tc.dataset.codes.split(' ').includes(c)) { tc.textContent = 'Coupon ' + c + ' is saved with your request.'; tc.hidden = false; }
  }

  // Google Ads: count taps on the number, to text or to call, once a phone-click conversion is set (gads_call in build.py).
  document.addEventListener('click', e => {
    if (window.lmAdsCall && typeof window.gtag === 'function' && e.target.closest && e.target.closest('a[href^="tel:"], a[href^="sms:"]')) {
      window.gtag('event', 'conversion', {send_to: window.lmAdsCall});
    }
  });

  const y = document.getElementById('yr'); if (y) y.textContent = new Date().getFullYear();
}

// offer landing pages (chimney-stone-repair, step-stoop-repair, fireplace-indoor-stone): pick an offer, three-step form
{
  const form = document.getElementById('lp-form');
  const data = document.getElementById('lp-offers');
  if (form && data) {
    const cfg = JSON.parse(data.textContent), {end, offers: OFFERS} = cfg, E = cfg.ended;
    const $ = id => document.getElementById(id);
    const track = (event, d) => { (window.dataLayer = window.dataLayer || []).push(Object.assign({event}, d || {})); };
    const [ey, em, ed] = end.split('-').map(Number);
    const today = new Date(); today.setHours(0, 0, 0, 0);
    const days = Math.max(0, Math.round((new Date(ey, em - 1, ed) - today) / 864e5));
    const ended = days === 0;
    let cur = cfg.default;

    const setOffer = (k, user) => {
      if (!OFFERS[k] || ended) return;
      cur = k; const o = OFFERS[k];
      $('c-tag').textContent = o.tag; $('c-big').textContent = o.big; $('c-sub').textContent = o.sub;
      $('c-terms').textContent = o.terms; $('c-code').textContent = o.code;
      $('r-text').textContent = o.ribbon; $('k-title').textContent = o.cta;
      $('f-submit').textContent = o.btn; $('f-offer').value = k; $('f-code').value = o.code;
      document.querySelectorAll('.ocard').forEach(c => {
        const on = c.dataset.k === k; c.setAttribute('aria-current', on);
        c.querySelector('button').textContent = on ? 'Selected ✓' : 'Choose this bonus';
      });
      if (user) track('lp_offer_select', {offer: k});
    };
    document.querySelectorAll('[data-pick]').forEach(b => b.addEventListener('click', () => {
      setOffer(b.dataset.pick, true);
      try { history.replaceState(null, '', '#offer-' + b.dataset.pick); } catch (e) {}
      $('claim').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
    }));
    const qs = new URLSearchParams(location.search);
    const fromUrl = () => { const h = location.hash.slice(1); return h.startsWith('offer-') ? h.slice(6) : qs.get('offer'); };
    if (OFFERS[fromUrl()]) setOffer(fromUrl());
    window.addEventListener('hashchange', () => { if (OFFERS[fromUrl()]) setOffer(fromUrl()); });

    $('c-days').textContent = days;
    $('r-days').textContent = days === 1 ? 'Ends tomorrow.' : 'Ends ' + cfg.endLabel + ', ' + days + ' days left.';
    if (ended) { // after the end date: the free inspection alone
      $('c-tag').textContent = 'Always free'; $('c-big').textContent = E.big; $('c-sub').textContent = E.sub;
      $('c-terms').textContent = 'The winter bonus has ended.'; document.querySelector('.ticket-stub').style.display = 'none';
      $('r-text').textContent = E.ribbon; $('r-days').textContent = '';
      $('offers').hidden = true; $('k-title').textContent = E.title;
      $('f-submit').textContent = E.btn; $('f-offer').value = 'none'; $('f-code').value = '';
    }

    const steps = [...form.querySelectorAll('.fstep')], bars = form.querySelectorAll('.prog i');
    let si = 0;
    const err = m => { steps[si].querySelector('[data-err]').textContent = m || ''; };
    const check = i => {
      if (i === 0 && !steps[0].querySelector('input:checked')) return 'Pick at least one, or choose "Not sure".';
      if (i === 1 && !$('f-town').value.trim()) { $('f-town').focus(); return 'Please add your town or ZIP so we know you are in our area.'; }
      if (i === 2) {
        if (!$('f-name').value.trim()) { $('f-name').focus(); return 'Please add your name.'; }
        if ($('f-phone').value.replace(/\D/g, '').length < 10) { $('f-phone').focus(); return 'Please add a phone number with area code.'; }
        const e = $('f-email'); if (e.value && !e.checkValidity()) { e.focus(); return 'That email address looks incomplete.'; }
        if (e.required && !e.value.trim()) { e.focus(); return 'Please add your email, or choose text or call.'; }
      }
      return '';
    };
    const go = i => {
      steps.forEach((s, j) => { s.hidden = j !== i; });
      bars.forEach((b, j) => b.classList.toggle('on', j <= i));
      si = i; $('prog-l').textContent = 'Step ' + (i + 1) + ' of 3';
      const first = steps[i].querySelector('input'); if (first) first.focus({preventScroll: true});
      if ($('claim').getBoundingClientRect().top < 0) $('claim').scrollIntoView();
      track('lp_step', {step: i + 1, offer: cur});
    };
    form.querySelectorAll('[data-next]').forEach(b => b.addEventListener('click', () => { const m = check(si); err(m); if (!m) go(si + 1); }));
    form.querySelectorAll('[data-back]').forEach(b => b.addEventListener('click', () => { err(''); go(si - 1); }));
    steps[0].addEventListener('change', () => err(''));
    steps[2].addEventListener('change', e => { if (e.target.name === 'contact_pref') err(''); });
    form.addEventListener('keydown', e => { if (e.key === 'Enter' && si < 2 && e.target.tagName === 'INPUT') { e.preventDefault(); steps[si].querySelector('[data-next]').click(); } });
    form.addEventListener('input', () => track('lp_form_start', {offer: cur}), {once: true});

    form.addEventListener('submit', async e => {
      e.preventDefault();
      const m = check(2); err(m); if (m) return;
      const st = form.querySelector('.form-status'), body = form.querySelector('.fbody'), btn = $('f-submit');
      const show = t => { st.textContent = t; st.classList.add('show'); };
      const o = OFFERS[cur], q2 = form.querySelector('input[name=q2]:checked');
      const src = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'gclid'].map(n => qs.get(n) ? n + '=' + qs.get(n) : '').filter(Boolean).join(', ');
      $('f-message').value = [
        cfg.page,
        ended ? 'Offer: none (ended)' : 'Offer: ' + o.tag + ' (code ' + o.code + ')',
        cfg.q2 + ': ' + (q2 ? q2.value : 'not given'),
        $('f-msg').value.trim() ? 'Note: ' + $('f-msg').value.trim() : '',
        src ? 'Ad source: ' + src : ''
      ].filter(Boolean).join('\n');
      const ep = form.dataset.lpEndpoint;
      if (!ep) { show('Online requests are not connected yet. Please text ' + form.dataset.phone + ' with code ' + $('f-code').value + '.'); return; }
      btn.disabled = true; btn.textContent = 'Sending…';
      try {
        const res = await fetch(ep, {method: 'POST', body: new FormData(form), headers: {Accept: 'application/json'}});
        if (!res.ok) throw new Error(res.status);
        track('lp_lead', {offer: cur});
        if (form.dataset.thanks) { location.href = form.dataset.thanks + (ended ? '' : '&code=' + encodeURIComponent(o.code)); return; }
        body.innerHTML = '<div class="lp-done"><h2>Your request is in.</h2><p></p><ol></ol></div>';
        cfg.done.forEach(t => { const li = document.createElement('li'); li.textContent = t; body.querySelector('ol').appendChild(li); });
        body.querySelector('p').textContent = ended ? 'We have your details and will be in touch soon.' : 'Your ' + o.tag.toLowerCase() + ' (code ' + o.code + ') is saved with your request.';
        $('claim').scrollIntoView({block: 'nearest'});
      } catch (er) {
        btn.disabled = false; btn.textContent = ended ? E.btn : o.btn;
        show('That did not go through. Please text ' + form.dataset.phone + ' instead.');
      }
    });
    document.querySelectorAll('[data-track]').forEach(a => a.addEventListener('click', () => track('lp_call_click', {where: a.dataset.track, offer: cur})));
  }
}
