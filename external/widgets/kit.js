/* Small helpers shared by the book's interactives. MIT License.
   Kit.svg(tag, attrs, parent, text)    make an SVG element
   Kit.html(tag, attrs, parent, text)   make an HTML element (attrs may include onclick, class, ...)
   Kit.clear(node)                      remove everything inside
   Kit.drag(node, {start, move, end, key})  pointer dragging in SVG units, plus arrow keys. move(x, y, dx, dy); key(dx, dy) gets -1, 0 or 1
   Kit.say(text)                        read out by screen readers (needs nothing else on the page)
   Kit.rng(seed)                        repeatable random numbers: r() in [0,1), r.int(a, b) inclusive, r.pick(list), r.shuffle(list)
   Kit.gcd(a, b), Kit.frac(n, d) -> [n, d] in lowest terms with d > 0
   Kit.color                            the book's palette
*/
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  function set(e, a) {
    for (var k in a || {}) {
      if (typeof a[k] === 'function') e[k] = a[k];
      else if (/^aria-/.test(k) && a[k] !== null && a[k] !== undefined) e.setAttribute(k, String(a[k]));     // aria-pressed needs the words true and false
      else if (a[k] !== null && a[k] !== undefined && a[k] !== false) e.setAttribute(k, a[k] === true ? '' : a[k]);
    }
    return e;
  }
  function add(e, p, t) { if (t !== undefined && t !== null) e.textContent = t; if (p) p.appendChild(e); return e; }
  var live;
  var Kit = {
    svg: function (tag, a, p, t) { return add(set(document.createElementNS(NS, tag), a), p, t); },
    html: function (tag, a, p, t) { return add(set(document.createElement(tag), a), p, t); },
    clear: function (n) { while (n.firstChild) n.removeChild(n.firstChild); return n; },
    point: function (svg, ev) {
      var q = svg.createSVGPoint(); q.x = ev.clientX; q.y = ev.clientY;
      var r = q.matrixTransform(svg.getScreenCTM().inverse()); return [r.x, r.y];
    },
    drag: function (node, h) {
      var svg = node.ownerSVGElement, last = null;
      node.style.touchAction = 'none'; node.style.cursor = 'grab';
      node.addEventListener('pointerdown', function (e) { e.preventDefault(); last = Kit.point(svg, e); node.setPointerCapture(e.pointerId); if (node.focus) node.focus(); if (h.start) h.start(last[0], last[1]); });
      node.addEventListener('pointermove', function (e) { if (!last) return; var q = Kit.point(svg, e); if (h.move) h.move(q[0], q[1], q[0] - last[0], q[1] - last[1]); last = q; });
      ['pointerup', 'pointercancel'].forEach(function (t) { node.addEventListener(t, function () { if (last && h.end) h.end(last[0], last[1]); last = null; }); });
      if (h.key) {
        node.setAttribute('tabindex', '0');
        node.addEventListener('keydown', function (e) {
          var d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
          if (d) { e.preventDefault(); h.key(d[0], d[1], e.shiftKey); }
        });
      }
    },
    say: function (t) {
      if (!live) live = Kit.html('div', { 'aria-live': 'polite', style: 'position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)' }, document.body);
      live.textContent = t;
    },
    rng: function (seed) {
      var s = (seed === undefined ? Math.floor(Math.random() * 4294967296) : seed) >>> 0;
      var r = function () { s = (s + 0x6D2B79F5) >>> 0; var t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
      r.int = function (a, b) { return a + Math.floor(r() * (b - a + 1)); };
      r.pick = function (l) { return l[Math.floor(r() * l.length)]; };
      r.shuffle = function (l) { l = l.slice(); for (var i = l.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = l[i]; l[i] = l[j]; l[j] = t; } return l; };
      return r;
    },
    gcd: function (a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; },
    frac: function (n, d) { var g = Kit.gcd(n, d) || 1; if (d < 0) g = -g; return [n / g, d / g]; },
    color: { orange: '#B34A0E', bright: '#F36E24', peach: '#F8C9A8', paper: '#FDF6F0', teal: '#1F6670', mint: '#BFDDE0', gray: '#5B5F66', light: '#D9DBDE', ink: '#23262B', gold: '#E0A526', white: '#FFFFFF' }
  };
  window.Kit = Kit;
})();
