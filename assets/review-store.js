/* Stakeholder review store. State lives in localStorage (as.review.v1) and travels as JSON files
   committed under reviews/<version>/. PIN entry is a convenience gate, not security: the repo is public. */
(function () {
  var me = document.currentScript && document.currentScript.src;
  var ROOT = me ? me.replace(/assets\/review-store\.js.*$/, '') : '';
  var KEY = 'as.review.v1', WHO = 'as.review.who', SCOPE = 'as.review.scope';
  function get() { try { return JSON.parse(localStorage.getItem(KEY)) || { schema: 1, items: {} }; } catch (e) { return { schema: 1, items: {} }; } }
  function put(s) { localStorage.setItem(KEY, JSON.stringify(s)); window.dispatchEvent(new CustomEvent('as:review')); }
  // ---- sha256 (small, sync; used when crypto.subtle is unavailable) ----
  function sha256(ascii) {
    function rr(v, a) { return (v >>> a) | (v << (32 - a)); }
    var mp = Math.pow, max = mp(2, 32), res = '', words = [], bl = ascii.length * 8, h = [], k = [], pc = 0, ic = {};
    for (var c = 2; pc < 64; c++) { if (!ic[c]) { for (var i = 0; i < 313; i += c) ic[i] = c; h[pc] = (mp(c, .5) * max) | 0; k[pc++] = (mp(c, 1 / 3) * max) | 0; } }
    h = h.slice(0, 8); ascii += '\x80'; while (ascii.length % 64 - 56) ascii += '\x00';
    for (i = 0; i < ascii.length; i++) { var j = ascii.charCodeAt(i); words[i >> 2] |= j << ((3 - i) % 4) * 8; }
    words[words.length] = ((bl / max) | 0); words[words.length] = (bl);
    for (j = 0; j < words.length;) {
      var w = words.slice(j, j += 16), oh = h; h = h.slice(0, 8);
      for (i = 0; i < 64; i++) {
        var w15 = w[i - 15], w2 = w[i - 2], a = h[0], e = h[4];
        var t1 = h[7] + (rr(e, 6) ^ rr(e, 11) ^ rr(e, 25)) + ((e & h[5]) ^ ((~e) & h[6])) + k[i] + (w[i] = (i < 16) ? w[i] : (w[i - 16] + (rr(w15, 7) ^ rr(w15, 18) ^ (w15 >>> 3)) + w[i - 7] + (rr(w2, 17) ^ rr(w2, 19) ^ (w2 >>> 10))) | 0);
        var t2 = (rr(a, 2) ^ rr(a, 13) ^ rr(a, 22)) + ((a & h[1]) ^ (a & h[2]) ^ (h[1] & h[2]));
        h = [(t1 + t2) | 0].concat(h); h[4] = (h[4] + t1) | 0;
      }
      for (i = 0; i < 8; i++) h[i] = (h[i] + oh[i]) | 0;
    }
    for (i = 0; i < 8; i++) for (j = 3; j + 1; j--) { var b = (h[i] >> (j * 8)) & 255; res += ((b < 16) ? 0 : '') + b.toString(16); }
    return res;
  }
  var cfg = { reviewers: [], workspace: null, version: null };
  var ready = Promise.all(['config/reviewers.json', 'config/workspace.json', 'config/version.json'].map(function (p) { return fetch(ROOT + p).then(function (r) { return r.json(); }).catch(function () { return null; }); }))
    .then(function (r) { cfg.reviewers = (r[0] && r[0].reviewers) || []; cfg.workspace = r[1]; cfg.version = r[2]; return cfg; });
  function now() { return new Date().toISOString(); }
  function uid() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }
  var R = window.ASR = {
    root: ROOT, ready: ready, cfg: cfg,
    scope: function () { var s = localStorage.getItem(SCOPE); if (s) return s; var v = cfg.version; return v ? 'alignsynch/' + v.project + '@' + v.version : 'alignsynch/alignsynch-web@2.2.0'; },
    setScope: function (s) { localStorage.setItem(SCOPE, s); window.dispatchEvent(new CustomEvent('as:review')); },
    who: function () { var id = sessionStorage.getItem(WHO); return cfg.reviewers.filter(function (r) { return r.id === id; })[0] || null; },
    signIn: function (rid, pin) {
      var r = cfg.reviewers.filter(function (x) { return x.id === rid; })[0]; if (!r || !/^\d{4}$/.test(pin)) return false;
      if (sha256(r.salt + ':' + pin) !== r.pin_sha256) return false;
      sessionStorage.setItem(WHO, rid); window.dispatchEvent(new CustomEvent('as:review')); return true;
    },
    signOut: function () { sessionStorage.removeItem(WHO); window.dispatchEvent(new CustomEvent('as:review')); },
    entry: function (id, scope) { var s = get(); var sc = s.items[scope || R.scope()] || {}; return sc[id] || { decisions: {}, comments: [] }; },
    all: function (scope) { return get().items[scope || R.scope()] || {}; },
    _edit: function (id, fn) { var s = get(), sc = R.scope(); s.items[sc] = s.items[sc] || {}; var e = s.items[sc][id] = s.items[sc][id] || { decisions: {}, comments: [] }; fn(e); put(s); },
    comment: function (id, kind, text) { var w = R.who(); if (!w || !text.trim()) return; R._edit(id, function (e) { e.comments.push({ id: uid(), by: w.id, at: now(), kind: kind, text: text.trim() }); }); },
    decide: function (id, status, text) { var w = R.who(); if (!w) return; R._edit(id, function (e) { e.decisions[w.id] = { status: status, at: now() }; if (text && text.trim()) e.comments.push({ id: uid(), by: w.id, at: now(), kind: status === 'approved' ? 'approval' : 'change-request', text: text.trim() }); }); },
    resolveComment: function (id, cid) { R._edit(id, function (e) { e.comments.forEach(function (c) { if (c.id === cid) c.resolved = now(); }); }); },
    summary: function (id, scope) {
      var e = R.entry(id, scope), n = cfg.reviewers.length || 2, ap = 0, ch = 0;
      Object.keys(e.decisions).forEach(function (k) { var d = e.decisions[k].status; if (d === 'approved') ap++; if (d === 'changes') ch++; });
      var open = e.comments.filter(function (c) { return !c.resolved; }).length;
      if (ch) return { key: 'changes', icon: '✎', word: 'Changes Requested', ap: ap, ch: ch, n: n, open: open };
      if (ap >= n) return { key: 'approved', icon: '✓', word: 'Approved', ap: ap, ch: ch, n: n, open: open };
      if (ap) return { key: 'partial', icon: '◐', word: 'Approved by ' + ap + ' of ' + n, ap: ap, ch: ch, n: n, open: open };
      if (open) return { key: 'commented', icon: '💬', word: 'Commented', ap: 0, ch: 0, n: n, open: open };
      return { key: 'none', icon: '◌', word: 'Not Reviewed', ap: 0, ch: 0, n: n, open: 0 };
    },
    exportObj: function (scope) {
      scope = scope || R.scope(); var w = R.who();
      return { format: 'alignsynch-review', schema: 1, scope: scope, version: scope.split('@')[1], exported_at: now(), exported_by: w ? w.id : null, items: R.all(scope) };
    },
    download: function (scope) {
      var o = R.exportObj(scope), d = new Date(), pad = function (x) { return ('0' + x).slice(-2); };
      var name = 'review-' + o.version + '-' + (o.exported_by || 'anon') + '-' + d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate()) + '-' + pad(d.getHours()) + pad(d.getMinutes()) + '.json';
      var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(o, null, 1)], { type: 'application/json' })); a.download = name; a.click(); return name;
    },
    merge: function (o) {
      if (!o || o.format !== 'alignsynch-review') throw new Error('Not an AlignSynch review file');
      var s = get(); var sc = s.items[o.scope] = s.items[o.scope] || {}; var added = 0;
      Object.keys(o.items || {}).forEach(function (id) {
        var a = sc[id] = sc[id] || { decisions: {}, comments: [] }, b = o.items[id];
        var have = {}; a.comments.forEach(function (c) { have[c.id] = c; });
        (b.comments || []).forEach(function (c) { if (!have[c.id]) { a.comments.push(c); added++; } else if (c.resolved && !have[c.id].resolved) have[c.id].resolved = c.resolved; });
        Object.keys(b.decisions || {}).forEach(function (k) { if (!a.decisions[k] || a.decisions[k].at < b.decisions[k].at) a.decisions[k] = b.decisions[k]; });
        a.comments.sort(function (x, y) { return x.at < y.at ? -1 : 1; });
      });
      put(s); return added;
    },
    loadCommitted: function (version) {
      return fetch(ROOT + 'reviews/' + version + '/index.json').then(function (r) { return r.json(); }).then(function (ix) {
        return Promise.all((ix.files || []).map(function (f) { return fetch(ROOT + 'reviews/' + version + '/' + f).then(function (r) { return r.json(); }).then(function (o) { R.merge(o); return f; }).catch(function () { return null; }); }));
      }).catch(function () { return []; });
    },
    name: function (rid) { var r = cfg.reviewers.filter(function (x) { return x.id === rid; })[0]; return r ? r.name : rid; },
    sha256: sha256
  };
})();
