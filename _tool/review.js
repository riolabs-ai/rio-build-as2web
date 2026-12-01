/* Review badge: every screen shows its stable id, canonical source file and review status.
   Click it inside the shell to open the Review panel (PIN sign-in, comment, request changes, approve). Vanilla JS, no deps. */
(function () {
  var S = window.AS_SCREENS || [];
  var me = document.currentScript && document.currentScript.src;
  var root = me ? me.replace(/assets\/review\.js.*$/, '') : '';
  function norm(u) {
    var url = new URL(u, root || location.href);
    var path = decodeURIComponent(url.pathname);
    var r = new URL(root || location.href).pathname;
    if (path.indexOf(r) === 0) path = path.slice(r.length);
    var q = Array.from(url.searchParams.entries()).filter(function (kv) { return kv[0] !== 'suggested'; })
      .sort(function (a, b) { return a[0] < b[0] ? -1 : 1; }).map(function (kv) { return kv[0] + '=' + kv[1]; }).join('&');
    return { path: path, q: q, hash: url.hash.replace(/^#/, '') };
  }
  function match(u) {
    var n = norm(u), best = null, score = -1, ex = false;
    S.forEach(function (s) {
      var k = norm(root + s.path);
      if (k.path !== n.path) return;
      var sc = 0;
      if (k.q === n.q) sc += 4; else if (k.q) return; else sc += 1;
      if (k.hash === n.hash) sc += 2; else if (k.hash) return;
      if (sc > score) { score = sc; best = s; ex = (k.q === n.q && k.hash === n.hash); }
    });
    if (!best) return null;
    return { s: best, exact: ex };
  }
  window.AS_REVIEW = { match: match, norm: norm, root: root };
  if (window.__asReviewBadge || document.documentElement.hasAttribute('data-as-shell')) return; window.__asReviewBadge = 1;
  function scope() { return localStorage.getItem('as.review.scope') || 'alignsynch/alignsynch-web@2.3.0'; }
  function status(id) {
    var s; try { s = JSON.parse(localStorage.getItem('as.review.v1')); } catch (e) {}
    var e = s && s.items && s.items[scope()] && s.items[scope()][id]; if (!e) return '<span aria-hidden="true">◌</span> Not Reviewed';
    var d = Object.keys(e.decisions || {}).map(function (k) { return e.decisions[k].status; });
    if (d.indexOf('changes') >= 0) return '<span aria-hidden="true">✎</span> Changes Requested';
    if (d.filter(function (x) { return x === 'approved'; }).length >= 2) return '<span aria-hidden="true">✓</span> Approved';
    if (d.indexOf('approved') >= 0) return '<span aria-hidden="true">◐</span> Approved by 1 of 2';
    if ((e.comments || []).length) return '<span aria-hidden="true">💬</span> Commented';
    return '<span aria-hidden="true">◌</span> Not Reviewed';
  }
  window.addEventListener('storage', function () { if (document.getElementById('as-review-badge')) render(); });
  function render() {
    var m = match(location.href);
    var id = m ? m.s.id + (m.exact ? '' : '~variant') : 'unregistered';
    var src = m ? m.s.src : location.pathname.split('/').slice(-2).join('/');
    var el = document.getElementById('as-review-badge');
    if (!el) {
      el = document.createElement('div'); el.id = 'as-review-badge';
      el.setAttribute('role', 'note'); el.setAttribute('aria-label', 'Review badge');
      el.style.cssText = 'position:fixed;right:8px;bottom:8px;z-index:2147483646;max-width:min(92vw,360px);font:500 11px/1.35 Inter,system-ui,sans-serif;color:#363d49;background:rgba(255,255,255,.96);border:1px solid #c5d0d5;border-radius:6px;padding:4px 8px;box-shadow:0 1px 4px rgba(55,71,79,.18);cursor:pointer;';
      el.addEventListener('click', function (ev) {
        if (ev.target.closest('a')) return;
        if (window.parent !== window) { try { window.parent.postMessage({ asReviewOpen: 1 }, '*'); } catch (x) {} }
        el.dataset.open = el.dataset.open ? '' : '1'; render();
      });
      if (document.querySelector('[data-tabbar]')) el.style.bottom = (innerWidth < 768 ? 64 : 8) + 'px';
      document.body.appendChild(el);
    }
    var open = !!el.dataset.open;
    el.innerHTML = '<span style="display:inline-flex;align-items:center;gap:4px;font-weight:600;color:#276a80">' +
      '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>Review</span> ' +
      '<code style="font:600 11px ui-monospace,monospace">' + id + '</code>' +
      (open ? '<div style="margin-top:3px;color:#4f5d6b;word-break:break-all">' + (m ? m.s.title + '<br>' : '') + 'Source: ' + src +
        (m && m.s.note ? '<br>Note: ' + m.s.note : '') + '<br>Status: ' + status(m ? m.s.id : '') + ' · ' + scope().split('@')[1] +
        (window.parent === window && m ? '<br><a href="' + root + 'index.html#/' + m.s.id + '" style="color:#04687f">Review in the Shell</a>' : '') + '</div>' : ' <span style="color:#4f5d6b">' + status(m ? m.s.id : '') + '</span>');
    el.title = 'Source: ' + src;
    try { if (window.parent !== window) window.parent.postMessage({ asReview: 1, id: id, href: location.href }, '*'); } catch (e) {}
  }
  if (document.body) render(); else document.addEventListener('DOMContentLoaded', render);
  window.addEventListener('hashchange', render);
  var rs = history.replaceState; history.replaceState = function () { var r = rs.apply(this, arguments); setTimeout(render); return r; };
  var ps = history.pushState; history.pushState = function () { var r = ps.apply(this, arguments); setTimeout(render); return r; };
})();
