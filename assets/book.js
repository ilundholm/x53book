/* Loaded in the head of every page of the book, before MathJax.

   MathJax draws the math on a page in a second or two, and then it writes a spoken description of every formula for screen readers. It doesn't say
   "ready" until all of those are done, which can take ten seconds or more. The question boxes wait for "ready" before they draw their own math and work out
   how tall the drag-and-drop blocks are. Meanwhile, readers would see \(x=7\), and blocks spilling over the next heading.
   1. Say "ready" as soon as the math is drawn. The spoken descriptions still get written, in the background. */
(function () {
  var opts;
  Object.defineProperty(window, 'MathJax', {
    configurable: true, enumerable: true,
    get: function () { return opts; },
    set: function (v) {                               // PreTeXt hands over its settings here. Add one step to them, and get out of the way.
      Object.defineProperty(window, 'MathJax', { value: v, writable: true, configurable: true, enumerable: true });
      var up = v && v.startup, ready = up && up.ready;
      if (ready) up.ready = function () {
        ready();
        var doc = MathJax.startup.document;
        if (doc && doc.savePromise) doc.savePromise = function () {};       // in MathJax 4, only the spoken descriptions use this
      };
    }
  });
})();

/* 2. A row of links under each section's title, since the pages are long on a phone. */
document.addEventListener('DOMContentLoaded', function () {
  var page = document.querySelector('.ptx-content > section.section'), head = page && page.querySelector('.heading');
  if (!head) return;
  var parts = [].slice.call(page.children).filter(function (e) { return e.matches('section.subsection, section.exercises') && e.id; }), row = [];
  parts.forEach(function (s) {
    var t = s.querySelector('.heading .title'), name = t ? t.textContent.replace(/[.\s]+$/, '') : '';
    var known = /^(Play|Teacher.s Lens|Check Yourself|Teach It|Mixed Practice|Practice|Praxis Practice)$/.test(name);
    if (!known && row.some(function (r) { return r[0] === 'Why it works'; })) return;      // the "why" subsections share one link, to the first of them
    row.push([known ? name : 'Why it works', s.id]);
  });
  if (row.length < 3) return;
  var nav = document.createElement('nav');
  nav.className = 'jump'; nav.setAttribute('aria-label', 'On this page');
  row.forEach(function (r) { var a = document.createElement('a'); a.href = '#' + r[1]; a.textContent = r[0]; nav.appendChild(a); });
  head.insertAdjacentElement('afterend', nav);
});

/* 3. Some replies and saved answers are written later still, and nothing tells MathJax. Watch for math code that turns up late, and draw it. */
(function () {
  var tried = new WeakSet(), timer = 0, began = Date.now();
  function late() {                                   // the elements that directly hold undrawn math
    var walk = document.createTreeWalker(document.querySelector('.ptx-content') || document.body, NodeFilter.SHOW_TEXT), n, found = [];
    while ((n = walk.nextNode())) {
      if (!/\\\(|\\\[|\\begin\{/.test(n.nodeValue) || tried.has(n)) continue;
      var p = n.parentElement;
      if (!p || p.closest('script, style, textarea, pre, code, mjx-container')) continue;
      tried.add(n);
      p.classList.add('process-math');
      if (found.indexOf(p) < 0) found.push(p);
    }
    return found.filter(function (e) { return !found.some(function (o) { return o !== e && o.contains(e); }); });
  }
  function draw() {
    timer = 0;
    var els = late();
    if (!els.length) return;
    try { MathJax.typeset(els); }                                                             // now
    catch (e) { MathJax.typesetPromise(els).catch(function (x) { console.warn('math:', x.message); }); }  // or once a missing piece has loaded
  }
  function soon() { if (!timer) timer = setTimeout(draw, 40); }
  (function begin() {                                 // start once the page's own math has been drawn
    var up = window.MathJax && MathJax.typesetPromise && (document.querySelector('mjx-container') || Date.now() - began > 5000);
    if (!up) return setTimeout(begin, 100);
    new MutationObserver(soon).observe(document.body, { childList: true, subtree: true, characterData: true });
    soon();
  })();
})();
