// maths-edu-4all: small helpers (mobile menu, active chapter in the sidebar)
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.querySelector('.nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  var links = document.querySelectorAll('.side a[href^="#"]');
  if (!links.length || !('IntersectionObserver' in window)) return;
  var byId = {};
  links.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
  var obs = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting && byId[e.target.id]) {
        links.forEach(function (a) { a.classList.remove('active'); });
        byId[e.target.id].classList.add('active');
      }
    });
  }, { rootMargin: '-90px 0px -70% 0px' });
  Object.keys(byId).forEach(function (id) {
    var el = document.getElementById(id);
    if (el) obs.observe(el);
  });
})();
// home page: show a sample chapter chosen at random; the button shows another one
(function () {
  var data = document.getElementById('samples');
  if (!data) return;
  var list;
  try { list = JSON.parse(data.textContent); } catch (e) { return; }
  if (!list.length) return;
  var cur = -1;
  function set(id, prop, v) { var el = document.getElementById(id); if (el) el[prop] = v; }
  function pick() {
    var i = Math.floor(Math.random() * list.length);
    if (list.length > 1 && i === cur) i = (i + 1 + Math.floor(Math.random() * (list.length - 1))) % list.length;
    return i;
  }
  function show(i) {
    cur = i;
    try { sessionStorage.setItem('sampleChapter', String(i)); } catch (e) {}
    var s = list[i];
    set('smp-k', 'innerHTML', s.k); set('smp-t', 'innerHTML', s.t); set('smp-d', 'innerHTML', s.d);
    set('smp-read', 'href', s.read); set('smp-page', 'href', s.read);
    set('smp-nb', 'href', s.nb); set('smp-nb', 'textContent', s.nbl);
    set('smp-size', 'innerHTML', s.size);
    set('smp-img', 'src', s.img); set('smp-img', 'alt', s.alt);
  }
  // keep the chosen chapter while the visitor reads it and comes back (same browser tab)
  var saved = -1;
  try { saved = parseInt(sessionStorage.getItem('sampleChapter'), 10); } catch (e) {}
  show(saved >= 0 && saved < list.length ? saved : pick());
  var btn = document.getElementById('smp-next');
  if (btn && list.length > 1) { btn.hidden = false; btn.addEventListener('click', function () { show(pick()); }); }
})();
// home page: show two of the hero pictures, from two different modules, chosen at random
(function () {
  var box = document.getElementById('hero-figs');
  if (!box) return;
  var figs = Array.prototype.slice.call(box.querySelectorAll('figure.hfig'));
  var mods = [];
  figs.forEach(function (f) { if (mods.indexOf(f.dataset.mod) < 0) mods.push(f.dataset.mod); });
  if (mods.length < 2) return;
  var i = Math.floor(Math.random() * mods.length), j = Math.floor(Math.random() * (mods.length - 1));
  if (j >= i) j++;
  var pick = [mods[Math.min(i, j)], mods[Math.max(i, j)]];
  var chosen = pick.map(function (m) {
    var c = figs.filter(function (f) { return f.dataset.mod === m; });
    return c[Math.floor(Math.random() * c.length)];
  });
  figs.forEach(function (f) { f.hidden = chosen.indexOf(f) < 0; });
})();
