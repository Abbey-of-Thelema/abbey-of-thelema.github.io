/* Score sheet grade filter (Abbey of Thelema).
   The grade pills in the key at the top become buttons. Tapping one shows only the finds with that grade
   and hides the cards and sections left with none. Tapping it again shows everything. */
(function () {
  'use strict';
  var sheet = document.querySelector('.sheet');
  var key = sheet && sheet.querySelector('.hero .key');
  if (!key) return;

  var css = document.createElement('style');
  css.textContent =
    '.sheet .key button.pill{border:0;margin:0;min-height:32px;cursor:pointer;-webkit-appearance:none;appearance:none}' +
    '.sheet .key button.pill[aria-pressed="true"]{box-shadow:0 0 0 2px #12224a}' +
    '.sheet .key.is-filtering button.pill[aria-pressed="false"]{opacity:.5}' +
    '.sheet .key button.pill:disabled{opacity:.85;cursor:default}' +
    '.sheet .key button.pill:focus-visible{outline:3px solid #12224a;outline-offset:2px}' +
    '.sheet [data-filtered-out]{display:none!important}';
  document.head.appendChild(css);

  var GRADES = ['aha', 'says', 'corr', 'ours', 'poss', 'weak', 'contra'];
  var slice = function (list) { return Array.prototype.slice.call(list); };
  var finds = slice(sheet.querySelectorAll('[data-g]'));
  var boxes = slice(sheet.querySelectorAll('.card, details'));
  var heads = slice(sheet.querySelectorAll('h2.sec'));
  var buttons = [];
  var current = null;
  var hint = 'Tap a grade to see only its finds.';

  function has(el, g) { return (' ' + el.getAttribute('data-g') + ' ').indexOf(' ' + g + ' ') > -1; }
  function show(el, on) { if (on) el.removeAttribute('data-filtered-out'); else el.setAttribute('data-filtered-out', ''); }
  function hidden(el) { return el.hasAttribute('data-filtered-out'); }

  var status = document.createElement('p');
  status.className = 'note';
  status.setAttribute('role', 'status');
  status.textContent = hint;
  key.parentNode.insertBefore(status, key.nextSibling);

  slice(key.querySelectorAll('.pill')).forEach(function (span) {
    var g = null;
    GRADES.forEach(function (x) { if (span.classList.contains(x)) g = x; });
    if (!g) return;
    var n = finds.filter(function (f) { return has(f, g); }).length;
    var b = document.createElement('button');
    b.type = 'button';
    b.className = span.className;
    b.textContent = span.textContent;
    b.setAttribute('data-grade', g);
    b.setAttribute('aria-pressed', 'false');
    b.setAttribute('aria-label', span.textContent + ', ' + n + (n === 1 ? ' find' : ' finds'));
    if (!n) b.disabled = true;
    span.parentNode.replaceChild(b, span);
    buttons.push(b);
  });

  function apply(g) {
    current = g;
    key.classList.toggle('is-filtering', !!g);
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-grade') === g)); });
    var shown = 0;
    finds.forEach(function (f) {
      var on = !g || has(f, g);
      show(f, on);
      if (on) shown++;
    });
    boxes.forEach(function (box) {
      var on = !g || slice(box.querySelectorAll('[data-g]')).some(function (f) { return !hidden(f); });
      show(box, on);
      if (g && on && box.tagName === 'DETAILS') box.open = true;
    });
    heads.forEach(function (h) {
      var on = !g;
      for (var el = h.nextElementSibling; !on && el && !(el.tagName === 'H2' && el.classList.contains('sec')); el = el.nextElementSibling) {
        if (!hidden(el) && (el.classList.contains('card') || el.tagName === 'DETAILS')) on = true;
      }
      show(h, on);
    });
    if (!g) { status.textContent = hint; return; }
    var name = '';
    buttons.forEach(function (b) { if (b.getAttribute('data-grade') === g) name = b.textContent; });
    status.textContent = 'Showing ' + shown + (shown === 1 ? ' find' : ' finds') + ' marked ' + name + '. Tap it again to show everything.';
  }

  key.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('button.pill') : null;
    if (!b || b.disabled) return;
    var g = b.getAttribute('data-grade');
    apply(current === g ? null : g);
  });
})();
