/* Novex Engineering LTD — site interactions */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;

  /* Logo intro: plays once per visit, then reveals the page */
  (function intro() {
    var skip = reduce || root.classList.contains('no-preload') || !document.querySelector('.preloader');
    var ready = function () { root.classList.add('is-ready'); setTimeout(function () { root.classList.add('is-gone'); }, skip ? 0 : 1100); };
    if (skip) { ready(); return; }
    document.body.style.overflow = 'hidden';
    setTimeout(function () { document.body.style.overflow = ''; ready(); }, 2000);
  })();

  /* Stagger reveal items that share a parent */
  var groups = new Map();
  document.querySelectorAll('.reveal').forEach(function (el) {
    var p = el.parentElement, n = groups.get(p) || 0;
    if (n) el.style.transitionDelay = Math.min(n, 4) * 90 + 'ms';
    groups.set(p, n + 1);
  });

  /* Navbar: glass at top, floating white after scrolling */
  var navWrap = document.querySelector('.nav-wrap');
  if (navWrap) {
    var onScroll = function () { navWrap.classList.toggle('is-scrolled', window.scrollY > 80); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* Mobile menu */
  var menu = document.querySelector('.mobile-menu');
  document.querySelectorAll('[data-menu-open]').forEach(function (b) {
    b.addEventListener('click', function () { menu.classList.add('is-open'); document.body.style.overflow = 'hidden'; });
  });
  document.querySelectorAll('[data-menu-close]').forEach(function (b) {
    b.addEventListener('click', function () { menu.classList.remove('is-open'); document.body.style.overflow = ''; });
  });

  /* Typing animation on highlighted words */
  /* Types a phrase, holds, deletes it and types the next one — loops forever */
  function typeIn(el) {
    var words = (el.getAttribute('data-words') || el.getAttribute('data-text') || el.textContent).split('|');
    if (reduce) { el.textContent = words[0]; return; }
    var w = 0, i = 0, deleting = false;
    el.textContent = '\u200b';
    (function step() {
      var word = words[w];
      if (!deleting) {
        el.textContent = word.slice(0, ++i) || '\u200b';
        if (i === word.length) { deleting = true; return setTimeout(step, words.length > 1 ? 2200 : 999999); }
        setTimeout(step, 75 + Math.random() * 40);
      } else {
        el.textContent = word.slice(0, --i) || '\u200b';
        if (i === 0) { deleting = false; w = (w + 1) % words.length; return setTimeout(step, 350); }
        setTimeout(step, 38);
      }
    })();
  }

  /* Scroll-driven reveals */
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target;
      if (el.classList.contains('reveal') || el.hasAttribute('data-draw')) el.classList.add('is-in');
      if (el.hasAttribute('data-typing')) {
        var inHero = el.closest('.hero');
        if (inHero && !root.classList.contains('is-ready')) {
          el.textContent = '\u200b';
          var wait = setInterval(function () { if (root.classList.contains('is-ready')) { clearInterval(wait); setTimeout(function () { typeIn(el); }, 500); } }, 100);
        } else typeIn(el);
      }
      if (el.hasAttribute('data-count')) countUp(el);
      io.unobserve(el);
    });
  }, { threshold: 0.2 });
  document.querySelectorAll('.reveal, [data-typing], [data-count], [data-draw]').forEach(function (el) { io.observe(el); });

  /* Count up numbers (keeps leading zeros and suffix like "+") */
  function countUp(el) {
    var raw = el.getAttribute('data-count');
    var m = raw.match(/^(\d+)(.*)$/);
    if (!m || reduce) { el.textContent = raw; return; }
    var target = parseInt(m[1], 10), suffix = m[2], pad = m[1].length, t0 = null, dur = 1600;
    (function frame(ts) {
      if (!t0) t0 = ts;
      var p = Math.min((ts - t0) / dur, 1), eased = 1 - Math.pow(1 - p, 3);
      el.textContent = String(Math.round(target * eased)).padStart(pad, '0') + suffix;
      if (p < 1) requestAnimationFrame(frame);
    })(performance.now());
  }

  /* About statement: words turn from gray to black while scrolling */
  document.querySelectorAll('[data-scroll-words]').forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
    var spans = el.querySelectorAll('.w');
    function update() {
      var r = el.getBoundingClientRect(), vh = window.innerHeight;
      var p = (vh * 0.85 - r.top) / (r.height + vh * 0.35);
      p = Math.max(0, Math.min(1, p));
      var on = Math.round(p * spans.length);
      spans.forEach(function (s, i) { s.classList.toggle('is-on', i < on); });
    }
    if (reduce) { spans.forEach(function (s) { s.classList.add('is-on'); }); return; }
    update();
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
  });

  /* Landing project slider: hover or arrows pick the featured card */
  document.querySelectorAll('[data-slider]').forEach(function (slider) {
    var cards = Array.prototype.slice.call(slider.querySelectorAll('.pcard'));
    var idx = cards.findIndex(function (c) { return c.classList.contains('is-active'); });
    function set(i) {
      idx = (i + cards.length) % cards.length;
      cards.forEach(function (c, j) { c.classList.toggle('is-active', j === idx); });
    }
    cards.forEach(function (c, j) { c.addEventListener('mouseenter', function () { set(j); }); });
    var wrap = slider.closest('section');
    var prev = wrap.querySelector('[data-prev]'), next = wrap.querySelector('[data-next]');
    if (prev) prev.addEventListener('click', function () { set(idx - 1); });
    if (next) next.addEventListener('click', function () { set(idx + 1); });
  });

  /* Projects page filters */
  var filters = document.querySelectorAll('.filter');
  filters.forEach(function (f) {
    f.addEventListener('click', function () {
      filters.forEach(function (x) { x.classList.remove('is-active'); x.setAttribute('aria-pressed', 'false'); });
      f.classList.add('is-active'); f.setAttribute('aria-pressed', 'true');
      var cat = f.getAttribute('data-filter');
      document.querySelectorAll('.pgrid .pcard').forEach(function (c) {
        c.classList.toggle('is-hidden', cat !== 'all' && c.getAttribute('data-cat') !== cat);
      });
    });
  });

  /* Custom dropdown (keeps a hidden input for the form) */
  document.querySelectorAll('[data-select]').forEach(function (sel) {
    var btn = sel.querySelector('.select__btn'), list = sel.querySelector('.select__list');
    var input = sel.querySelector('input[type=hidden]'), value = sel.querySelector('.select__value');
    var opts = Array.prototype.slice.call(sel.querySelectorAll('.select__opt'));
    function open(o) {
      sel.classList.toggle('is-open', o); btn.setAttribute('aria-expanded', o ? 'true' : 'false');
      if (o) { var cur = opts.find(function (x) { return x.getAttribute('aria-selected') === 'true'; }) || opts[0]; setTimeout(function () { cur.focus(); }, 30); }
    }
    function choose(opt) {
      opts.forEach(function (x) { x.setAttribute('aria-selected', x === opt ? 'true' : 'false'); });
      input.value = opt.getAttribute('data-value'); value.textContent = input.value; value.classList.remove('is-placeholder');
      open(false); btn.focus();
    }
    btn.addEventListener('click', function () { open(!sel.classList.contains('is-open')); });
    btn.addEventListener('keydown', function (e) { if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); open(true); } });
    opts.forEach(function (o, i) {
      o.addEventListener('click', function () { choose(o); });
      o.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(o); }
        else if (e.key === 'ArrowDown') { e.preventDefault(); (opts[i + 1] || opts[0]).focus(); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); (opts[i - 1] || opts[opts.length - 1]).focus(); }
        else if (e.key === 'Escape' || e.key === 'Tab') { open(false); if (e.key === 'Escape') btn.focus(); }
      });
    });
    document.addEventListener('click', function (e) { if (!sel.contains(e.target)) open(false); });
  });

  /* Contact form: posts to a form service when configured, otherwise opens the mail app */
  var form = document.querySelector('[data-contact-form]');
  if (form) {
    form.addEventListener('submit', function (e) {
      var status = form.querySelector('.form__status');
      var endpoint = form.getAttribute('action');
      var data = new FormData(form);
      if (endpoint && endpoint.indexOf('http') === 0) {
        e.preventDefault();
        status.textContent = 'Sending…';
        fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
          .then(function (r) {
            if (!r.ok) throw new Error();
            form.reset();
            status.textContent = 'Thank you — we will get back to you within one business day.';
          })
          .catch(function () { status.textContent = 'Something went wrong. Please call +880 1727-333449.'; });
        return;
      }
      e.preventDefault();
      var body = ['Name: ' + data.get('name'), 'Email: ' + data.get('email'), 'Phone: ' + data.get('phone'),
        'Company: ' + data.get('company'), 'Project type: ' + data.get('type'), '', data.get('message')].join('\n');
      window.location.href = 'mailto:info@novexengg.com?subject=' + encodeURIComponent('Project inquiry — ' + (data.get('name') || '')) + '&body=' + encodeURIComponent(body);
      status.textContent = 'Your email app is opening with the message ready to send.';
    });
  }

  /* Background videos: play only when available and not on reduced motion */
  document.querySelectorAll('video[data-bg]').forEach(function (v) {
    if (reduce) { v.removeAttribute('autoplay'); v.pause(); }
  });
})();
