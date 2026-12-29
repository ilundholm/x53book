/* Let the frame grow with the interactive (works when the book is served from a website). MIT License. */
(function () {
  function fit() {
    try {
      var f = window.frameElement; if (!f) return;
      var h = document.querySelector('.card').getBoundingClientRect().height + 12;
      f.style.width = '100%'; f.style.aspectRatio = 'auto'; f.style.height = Math.ceil(h) + 'px'; f.removeAttribute('height');
      var p = f.parentElement; if (p) { p.style.height = 'auto'; p.style.paddingTop = '0'; p.style.aspectRatio = 'auto'; }
    } catch (e) { /* opened from a file: keep the fixed shape */ }
  }
  window.fitFrame = fit;
  window.addEventListener('load', fit); window.addEventListener('resize', fit);
  if (window.ResizeObserver) document.addEventListener('DOMContentLoaded', function () { new ResizeObserver(fit).observe(document.querySelector('.card')); });
})();
