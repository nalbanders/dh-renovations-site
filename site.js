(function () {
  var S = JSON.parse(document.getElementById('i18n').textContent);
  var WA = 'https://wa.me/17864394194?text=';

  // Pre-filled WhatsApp links in the page's language
  document.querySelectorAll('a[data-wa]').forEach(function (a) {
    var msg = S['wa_' + a.getAttribute('data-wa')] || S.wa_default;
    a.href = WA + encodeURIComponent(msg);
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
  });

  // Language toggle remembers the choice; a saved choice redirects only on a fresh arrival
  try {
    document.querySelectorAll('a[data-setlang]').forEach(function (a) {
      a.addEventListener('click', function () { localStorage.setItem('dh-lang', a.getAttribute('data-setlang')); });
    });
    var saved = localStorage.getItem('dh-lang');
    var sameSite = document.referrer && document.referrer.indexOf(location.host) !== -1 && location.host !== '';
    if (saved && saved !== S.lang && !sameSite) {
      var other = document.querySelector('a[data-setlang="' + saved + '"]');
      if (other) location.replace(other.href);
    }
  } catch (e) {}

  // Quote form -> WhatsApp
  var form = document.getElementById('quote-form');
  var err = document.getElementById('q-err');
  if (form && err) {
    form.addEventListener('input', function () { err.textContent = ''; });
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var name = form.elements.name.value.trim();
      if (!name) { err.textContent = S.err_name; form.elements.name.focus(); return; }
      var lines = [S.wa_form_intro.replace('{name}', name),
        S.l_service + ': ' + form.elements.service.value];
      var city = form.elements.city.value.trim();
      var msg = form.elements.msg.value.trim();
      if (city) lines.push(S.l_city + ': ' + city);
      if (msg) lines.push(msg);
      window.open(WA + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  }

  // Before/after: the "before" layer lifts away as the frame scrolls up the screen. No tap needed.
  var frames = [].slice.call(document.querySelectorAll('[data-ba]'));
  if (frames.length) {
    var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var ticking = false;
    var update = function () {
      ticking = false;
      var vh = window.innerHeight;
      frames.forEach(function (f) {
        var r = f.getBoundingClientRect();
        var p = (vh * 0.82 - (r.top + r.height / 2)) / (vh * 0.42);
        p = still ? 0.5 : Math.max(0, Math.min(1, p));
        f.style.setProperty('--p', p.toFixed(3));
      });
    };
    update();
    if (!still) {
      window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
      window.addEventListener('resize', update);
    }
  }

  var yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();
})();
