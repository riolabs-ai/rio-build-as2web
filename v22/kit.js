/* AlignSynch v2.2 prototype kit: tokens, dialogs, toasts, menus, saved preferences, type-ahead.
   Vanilla JS, no build step. Every value comes from tokens/*.json, with the user's own overrides in localStorage. */
(function () {
  var me = document.currentScript && document.currentScript.src;
  var ROOT = me ? me.replace(/v22\/kit\.js.*$/, '') : '../';
  var LS_TOK = 'as.tokens.user.v1', LS_PREF = 'as.prefs.v1';
  var AS = window.AS = window.AS || {};
  AS.root = ROOT;
  function lsGet(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  AS.lsGet = lsGet; AS.lsSet = lsSet;

  // ---------- tokens ----------
  // Resolution order: user override (localStorage) > user.json > system.json (runtime sample values) > global.json
  var TOK = window.AS_TOKENS_BAKED || {}, LEX = {};
  function flat(files) {
    var map = {};
    files.forEach(function (f) { (f.tokens || []).forEach(function (t) { map[t.key] = t; if (t.type === 'lexicon' || t.type === 'enum') LEX[t.key] = t.value; }); });
    return map;
  }
  function val(key) {
    var o = lsGet(LS_TOK, {});
    if (Object.prototype.hasOwnProperty.call(o, key)) return o[key];
    var t = TOK[key]; return t ? t.value : undefined;
  }
  function filt(v, f) {
    v = v == null ? '' : String(v);
    if (f === 'upper') return v.toUpperCase();
    if (f === 'lower') return v.toLowerCase();
    if (f === 'initials') return v.split(/\s+/).map(function (w) { return w.charAt(0); }).join('').slice(0, 2).toUpperCase();
    if (f === 'title') return v.replace(/\b\w/g, function (c) { return c.toUpperCase(); });
    return v;
  }
  function resolve(s, depth) {
    depth = depth || 0; if (depth > 6 || typeof s !== 'string') return s;
    return s.replace(/\{\{\s*([\w.\-]+)(?:\|(\w+))?\s*\}\}/g, function (m, k, f) {
      var v = val(k);
      if (v === undefined) return m;
      if (Array.isArray(v)) v = v.map(function (x) { return x && x.label ? x.label : x; }).join(', ');
      if (typeof v === 'object' && v) v = v.label || JSON.stringify(v);
      return filt(resolve(String(v), depth + 1), f);
    });
  }
  AS.val = val; AS.resolve = resolve; AS.lex = function (k) { var v = val(k); return Array.isArray(v) ? v : (LEX[k] || []); };
  AS.tokensMap = function () { return TOK; };
  AS.setOverride = function (k, v) { var o = lsGet(LS_TOK, {}); if (v === undefined) delete o[k]; else o[k] = v; lsSet(LS_TOK, o); AS.render(); };
  AS.overrides = function () { return lsGet(LS_TOK, {}); };
  AS.render = function (scope) {
    (scope || document).querySelectorAll('[data-t]').forEach(function (el) { el.textContent = resolve(el.getAttribute('data-t')); });
    (scope || document).querySelectorAll('[data-t-attr]').forEach(function (el) {
      el.getAttribute('data-t-attr').split(';').forEach(function (pair) { var i = pair.indexOf('='); if (i > 0) el.setAttribute(pair.slice(0, i), resolve(pair.slice(i + 1))); });
    });
  };
  AS.loadTokens = function () {
    if (location.protocol === 'file:') return Promise.resolve(TOK);
    return Promise.all(['global', 'system', 'user'].map(function (n) { return fetch(ROOT + 'tokens/' + n + '.json').then(function (r) { return r.json(); }); }))
      .then(function (files) { TOK = flat(files); AS.tokenFiles = files; return TOK; })
      .catch(function () { return TOK; });
  };

  // ---------- toast ----------
  AS.toast = function (msg, icon) {
    var host = document.getElementById('as-toasts');
    if (!host) { host = document.createElement('div'); host.id = 'as-toasts'; host.setAttribute('role', 'status'); host.setAttribute('aria-live', 'polite');
      host.className = 'fixed inset-x-4 bottom-14 z-[60] flex flex-col items-center gap-2 sm:inset-x-auto sm:right-6 sm:items-end'; document.body.appendChild(host); }
    var t = document.createElement('div');
    t.className = 'flex max-w-sm items-center gap-2 rounded-md border bg-background px-4 py-3 text-sm text-foreground shadow-md';
    t.innerHTML = '<span aria-hidden="true" class="text-synch">' + (icon || '✓') + '</span><span></span>';
    t.lastChild.textContent = msg; host.appendChild(t);
    setTimeout(function () { t.remove(); }, 3200);
  };

  // ---------- dialogs ----------
  var lastFocus = null;
  AS.openDialog = function (id) {
    var d = document.getElementById(id); if (!d) return; lastFocus = document.activeElement; d.hidden = false;
    var f = d.querySelector('[autofocus],input,select,textarea,button:not([data-dialog-close])'); if (f) f.focus();
  };
  AS.closeDialog = function (d) { if (d) d.hidden = true; if (lastFocus) lastFocus.focus(); };

  // ---------- delegated clicks ----------
  document.addEventListener('click', function (e) {
    var a;
    if ((a = e.target.closest('[data-dialog-open]'))) { e.preventDefault(); AS.openDialog(a.getAttribute('data-dialog-open')); return; }
    if ((a = e.target.closest('[data-dialog-close]'))) { e.preventDefault(); AS.closeDialog(a.closest('[data-dialog]')); return; }
    if ((a = e.target.closest('[data-toast]'))) { if (a.tagName !== 'A') e.preventDefault(); AS.toast(resolve(a.getAttribute('data-toast'))); var go = a.getAttribute('data-then'); if (go) setTimeout(function () { location.href = go; }, 700); }
    if ((a = e.target.closest('[data-nav-open]'))) { var n = document.getElementById('mnav'); n.hidden = !n.hidden; }
    if ((a = e.target.closest('[data-nav-close]'))) { document.getElementById('mnav').hidden = true; }
    if ((a = e.target.closest('[data-menu-btn]'))) { var m = a.parentElement.querySelector('[data-menu]'); var open = m.hidden; document.querySelectorAll('[data-menu]').forEach(function (x) { x.hidden = true; }); m.hidden = !open; a.setAttribute('aria-expanded', open); return; }
    if (!e.target.closest('[data-menu]')) document.querySelectorAll('[data-menu]').forEach(function (x) { x.hidden = true; });
    if ((a = e.target.closest('[data-copy]'))) { e.preventDefault(); try { navigator.clipboard.writeText(resolve(a.getAttribute('data-copy'))); } catch (x) {} AS.toast('Link Copied'); }
    if ((a = e.target.closest('[data-reveal]'))) { e.preventDefault(); var r = document.getElementById(a.getAttribute('data-reveal')); if (r) { r.hidden = !r.hidden; a.setAttribute('aria-expanded', !r.hidden); } }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { document.querySelectorAll('[data-dialog]').forEach(function (d) { if (!d.hidden && !d.hasAttribute('data-static')) AS.closeDialog(d); }); document.querySelectorAll('[data-menu]').forEach(function (x) { x.hidden = true; }); }
  });
  document.addEventListener('submit', function (e) {
    var f = e.target; if (!f.hasAttribute('data-mock-submit')) return; e.preventDefault();
    var bad = Array.from(f.querySelectorAll('[required]')).filter(function (i) { return !i.value.trim() || (i.type === 'email' && !/^\S+@\S+\.\S+$/.test(i.value)); });
    f.querySelectorAll('[data-err]').forEach(function (x) { x.hidden = true; });
    if (bad.length) { bad.forEach(function (i) { var m = f.querySelector('[data-err="' + i.id + '"]'); if (m) m.hidden = false; i.setAttribute('aria-invalid', 'true'); }); bad[0].focus(); return; }
    var msg = f.getAttribute('data-toast-ok'); if (msg) AS.toast(resolve(msg));
    var to = f.getAttribute('data-mock-submit'); if (to) setTimeout(function () { location.href = to; }, msg ? 600 : 0);
  });

  // ---------- saved preferences ----------
  function prefs() { return lsGet(LS_PREF, {}); }
  AS.pref = function (k, d) { var p = prefs(); return Object.prototype.hasOwnProperty.call(p, k) ? p[k] : d; };
  AS.setPref = function (k, v) { var p = prefs(); p[k] = v; lsSet(LS_PREF, p); };
  function bindPrefs() {
    document.querySelectorAll('[data-pref]').forEach(function (el) {
      var k = el.getAttribute('data-pref'), p = prefs();
      if (Object.prototype.hasOwnProperty.call(p, k)) { if (el.type === 'checkbox') el.checked = !!p[k]; else if (el.type === 'radio') el.checked = el.value === p[k]; else el.value = p[k]; }
      el.addEventListener('change', function () { AS.setPref(k, el.type === 'checkbox' ? el.checked : el.value); if (!el.hasAttribute('data-quiet')) AS.toast('Saved'); document.dispatchEvent(new CustomEvent('as:pref', { detail: k })); });
    });
  }

  // ---------- type-ahead ----------
  function bindSuggest() {
    document.querySelectorAll('input[data-suggest]:not([data-suggest-bound])').forEach(function (inp, n) {
      inp.setAttribute('data-suggest-bound', '');
      var box = document.createElement('ul'); box.setAttribute('role', 'listbox'); box.id = inp.id + '-list';
      box.className = 'absolute left-0 right-0 top-full z-30 mt-1 max-h-56 overflow-auto rounded-md border bg-background p-1 text-sm shadow-md'; box.hidden = true;
      inp.parentElement.classList.add('relative'); inp.parentElement.appendChild(box);
      inp.setAttribute('role', 'combobox'); inp.setAttribute('aria-autocomplete', 'list'); inp.setAttribute('aria-controls', box.id); inp.setAttribute('aria-expanded', 'false');
      var idx = -1, items = [];
      function draw() {
        var q = inp.value.trim().toLowerCase();
        items = AS.lex(inp.getAttribute('data-suggest')).map(function (x) { return typeof x === 'string' ? { label: x } : x; })
          .filter(function (x) { return !q || x.label.toLowerCase().indexOf(q) >= 0 || (x.hint || '').toLowerCase().indexOf(q) >= 0; }).slice(0, 8);
        box.innerHTML = items.map(function (x, i) { return '<li role="option" id="' + box.id + '-' + i + '" aria-selected="' + (i === idx) + '" class="flex cursor-pointer items-center justify-between gap-3 rounded-sm px-2 py-2 ' + (i === idx ? 'bg-mist' : 'hover:bg-mist') + '"><span>' + x.label + '</span>' + (x.hint ? '<span class="text-xs text-muted-foreground">' + x.hint + '</span>' : '') + '</li>'; }).join('');
        box.hidden = !items.length || document.activeElement !== inp; inp.setAttribute('aria-expanded', !box.hidden);
        if (idx >= 0) inp.setAttribute('aria-activedescendant', box.id + '-' + idx); else inp.removeAttribute('aria-activedescendant');
      }
      function pick(i) { if (!items[i]) return; inp.value = items[i].label; box.hidden = true; idx = -1; inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true })); }
      inp.addEventListener('focus', function () { idx = -1; draw(); });
      inp.addEventListener('input', function (e) { if (e.isTrusted !== false) { idx = -1; draw(); } });
      inp.addEventListener('blur', function () { setTimeout(function () { box.hidden = true; inp.setAttribute('aria-expanded', 'false'); }, 150); });
      inp.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowDown') { e.preventDefault(); idx = Math.min(items.length - 1, idx + 1); draw(); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); idx = Math.max(0, idx - 1); draw(); }
        else if (e.key === 'Enter' && idx >= 0) { e.preventDefault(); pick(idx); }
      });
      box.addEventListener('mousedown', function (e) { var li = e.target.closest('li'); if (li) { e.preventDefault(); pick(+li.id.split('-').pop()); } });
    });
  }

  AS.bindSuggest = bindSuggest;
  function boot() {
    bindPrefs();
    AS.loadTokens().then(function () { AS.render(); bindSuggest(); document.documentElement.setAttribute('data-tokens', 'ready'); document.dispatchEvent(new Event('as:tokens')); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
