// Mobile menu, gentle reveal on scroll, and the home-page journey
// (Sahara dunes to the Adrar mountains). No dependencies.
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // ---------------------------------------------------------------- journey
  var journey = document.querySelector('.journey');
  if (!journey) return;
  var svg = journey.querySelector('svg');
  var layers = svg.querySelectorAll('.j-layer');
  var sun = svg.querySelector('.j-sun');
  var disc = svg.querySelector('.j-sun-disc');
  var stars = svg.querySelector('.j-stars');
  var dusk = svg.querySelector('.j-dusk');
  var sky0 = svg.querySelector('#sky0');
  var sky1 = svg.querySelector('#sky1');
  var intro = journey.querySelector('.j-intro');
  var stations = journey.querySelectorAll('.j-station');
  var route = journey.querySelector('.j-route i');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // sky keyframes: morning, afternoon, dusk
  var K = [
    { p: 0, top: [169, 211, 226], bot: [251, 238, 214], sun: [255, 227, 154] },
    { p: .55, top: [233, 196, 140], bot: [251, 230, 196], sun: [255, 206, 110] },
    { p: 1, top: [46, 55, 94], bot: [240, 163, 94], sun: [242, 107, 58] }
  ];
  function mix(a, b, t) { return a.map(function (v, i) { return Math.round(v + (b[i] - v) * t); }); }
  function rgb(c) { return 'rgb(' + c.join(',') + ')'; }
  function key(p) {
    var a = K[0], b = K[1];
    if (p > K[1].p) { a = K[1]; b = K[2]; }
    var t = (p - a.p) / (b.p - a.p);
    return { top: mix(a.top, b.top, t), bot: mix(a.bot, b.bot, t), sun: mix(a.sun, b.sun, t) };
  }
  function clamp(v) { return Math.max(0, Math.min(1, v)); }

  function draw(p) {
    for (var i = 0; i < layers.length; i++) {
      layers[i].setAttribute('transform', 'translate(' + (-p * +layers[i].getAttribute('data-travel')).toFixed(1) + ',0)');
    }
    var k = key(p);
    sky0.setAttribute('stop-color', rgb(k.top));
    sky1.setAttribute('stop-color', rgb(k.bot));
    disc.setAttribute('fill', rgb(k.sun));
    // a low morning sun rises over the dunes, then sets behind the mountains
    var sx = 1000 + p * 300, sy = 160 + 1900 * (p - .42) * (p - .42);
    sun.setAttribute('transform', 'translate(' + sx.toFixed(1) + ',' + sy.toFixed(1) + ')');
    stars.setAttribute('opacity', clamp((p - .72) / .28).toFixed(2));
    dusk.setAttribute('opacity', (clamp((p - .55) / .45) * .28).toFixed(2));
    if (intro) {
      var o = clamp(1 - p / .22);
      intro.style.opacity = o;
      intro.style.transform = 'translateY(' + (-(1 - o) * 30).toFixed(1) + 'px)';
      intro.style.visibility = o < .02 ? 'hidden' : 'visible';
    }
    // which place we are passing through
    var idx = p < .2 ? -1 : p < .48 ? 0 : p < .76 ? 1 : 2;
    for (var s = 0; s < stations.length; s++) stations[s].classList.toggle('on', s === idx);
    if (route) route.style.width = (p * 100).toFixed(1) + '%';
    journey.classList.toggle('late', p > .6);
  }

  if (reduce) { journey.classList.add('still'); draw(0); return; }

  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      var r = journey.getBoundingClientRect();
      var stage = journey.querySelector('.j-stage').offsetHeight;
      var span = journey.offsetHeight - stage;
      var top = parseFloat(getComputedStyle(journey.querySelector('.j-stage')).top) || 0;
      draw(span > 0 ? clamp((top - r.top) / span) : 0);
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  // let a test or a link jump to a point of the journey: #journey=0.5
  var m = location.hash.match(/journey=([\d.]+)/);
  if (m) draw(clamp(+m[1])); else onScroll();
})();
