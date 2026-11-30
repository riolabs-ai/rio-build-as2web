/* Unified prototype shell: screen list, state switcher, viewport toggle. Vanilla JS, no build step. */
(function () {
  var S = window.AS_SCREENS, GR = window.AS_GROUPS, R = window.AS_REVIEW;
  var $ = function (s) { return document.querySelector(s); }, $$ = function (s) { return Array.from(document.querySelectorAll(s)); };
  var frame = $('#frame'), wrap = $('#frame-wrap'), stage = $('#stage');
  var st = { id: S[0].id, url: S[0].path, vp: 1280, role: 'initiator', state: 'live', empty: '0' };
  var FID = { hifi: 'Hi-Fi Prototype', wire: 'Wireframe', ref: 'Reference' };
  var byId = {}; S.forEach(function (s) { byId[s.id] = s; });

  // ---- nav ----
  function renderNav(filter) {
    var f = (filter || '').toLowerCase(), html = '';
    GR.forEach(function (g) {
      var rows = S.filter(function (s) { return s.group === g && inVer(s) && (!f || (s.id + ' ' + s.title + ' ' + s.src).toLowerCase().indexOf(f) >= 0); });
      if (!rows.length) return;
      html += '<h2>' + g + '</h2>' + rows.map(function (s) {
        return '<button data-id="' + s.id + '" aria-current="' + (s.id === st.id) + '"><code>' + s.id + '</code><span class="t">' + s.title + '</span>' + (s.fid && s.fid !== 'hifi' ? '<span class="tag">' + FID[s.fid] + '</span>' : '') + '</button>';
      }).join('');
    });
    if (WS.mock) html = '<p class="hint" style="padding:12px 16px">' + WS.org.name + ' is a placeholder in this mockup. Pick AlignSynch to review.</p>';
    $('#nav').innerHTML = html || '<p class="hint" style="padding:8px">No screen matches.</p>';
    var n = S.filter(inVer).length; $('#count').textContent = WS.mock ? '0 screens' : n + ' screens';
  }
  $('#nav').addEventListener('click', function (e) { var b = e.target.closest('button[data-id]'); if (b) { go(b.dataset.id); $('.rail').classList.remove('open'); } });
  $('#q').addEventListener('input', function () { renderNav(this.value); });
  $('#menu').addEventListener('click', function () { var r = $('.rail'); r.classList.toggle('open'); this.setAttribute('aria-expanded', r.classList.contains('open')); });

  // ---- families: build a URL for role/state/empty ----
  var RD_STATE = { draft: 'state=draft', invited: 'state=invited', joined: 'state=joined', waiting: 'state=waiting', live: 'state=live', trial: 'state=live', 'trial-ended': 'state=trial-ended', 'extra-week': 'state=live', paused: 'state=trial-ended-extended' };
  var FAM = {
    rd: { role: 1, state: 1, build: function (cur) {
      if (st.role === 'counterparty' && (st.state === 'draft' || st.state === 'invited')) { hint('Before accepting, the Counterparty has no Relationship Detail (a Draft is never sent to them). Showing Join Step 1 instead.'); return 'app/counterparty-join.html?step=1'; }
      var hash = (cur.split('#')[1] || '');
      if (st.state === 'trial') hash = 'payment';
      var q = RD_STATE[st.state] + '&role=' + st.role + (st.state === 'extra-week' ? '&ext=1&from=extend' : '');
      return 'app/relationship-detail.html?' + q + (hash ? '#' + hash : '');
    } },
    as: { role: 1, state: 1, build: function () {
      var m = { paused: 'paused', 'trial-ended': 'lapsed' }[st.state];
      if (!m && ['live', 'trial', 'extra-week', 'joined', 'waiting'].indexOf(st.state) < 0) hint('The Assessment has Answer, Paused and Lapsed states only. Draft and Invite Sent have no Assessment yet; showing Answer.');
      var q = []; if (m) q.push('state=' + m); if (st.role === 'counterparty') q.push('role=counterparty');
      return 'app/assessment.html' + (q.length ? '?' + q.join('&') : '');
    } },
    pay: { role: 1, build: function () { return 'app/payment.html' + (st.role === 'counterparty' ? '?role=counterparty' : ''); } },
    myrel: { empty: 1, build: function () { return 'app/my-relationships.html' + (st.empty === '1' ? '?empty=1' : ''); } },
    tpl: { empty: 1, build: function (cur) {
      if (st.empty === '1') return 'app/templates.html?tab=mine&empty=1';
      return /tab=library/.test(cur) ? 'app/templates.html?tab=library' : 'app/templates.html?tab=mine';
    } },
  };
  FAM.v22role = { role: 1, build: function (cur) {
    var p = cur.split('?')[0], cp = /-c\.html$/.test(p), want = st.role === 'counterparty';
    var alt = want ? (cp ? p : p.replace(/\.html$/, '-c.html')) : (cp ? p.replace(/-c\.html$/, '.html') : p);
    if (S.some(function (s) { return s.path === alt; })) return alt;
    hint(want ? 'This screen is for the Initiator only, so it has no Counterparty version.' : 'This screen is for the Counterparty only.'); return cur;
  } };
  function famOf(s) { return s && s.fam && FAM[s.fam] ? FAM[s.fam] : null; }

  // ---- navigation ----
  function hint(t) { $('#hint').textContent = t || ''; }
  function setHash() {
    var h = '#/' + (byId[st.id] && byId[st.id].path === st.url ? st.id : 'u/' + encodeURIComponent(st.url)) + '?vp=' + st.vp + (WS.ver && WS.ver !== WS.def ? '&v=' + WS.ver : '');
    if (location.hash !== h) history.replaceState(null, '', h);
  }
  function go(id, keepHint) {
    var s = byId[id]; if (!s) return;
    st.id = id; st.url = s.path;
    if (s.role) st.role = s.role; if (s.state && s.fam !== 'wizard' && s.fam !== 'join' && s.fam !== 'tpl') st.state = s.state; if (s.empty) st.empty = s.empty;
    if (!keepHint) hint('');
    load();
  }
  function goUrl(url) {
    var keep = $('#hint').textContent;
    var m = R.match(R.root + url);
    if (m && m.exact) { st.id = m.s.id; st.url = m.s.path; } else { st.url = url; if (m) st.id = m.s.id; }
    load(); if (keep) hint(keep);
  }
  function load() {
    var target = new URL(st.url, R.root).href;
    if (frame.src !== target) frame.src = target;
    header(); setHash(); renderNav($('#q').value);
  }
  function header() {
    var m = R.match(R.root + st.url), s = m ? m.s : byId[st.id];
    var exact = m && m.exact;
    $('#t-group').textContent = s ? s.group : '';
    $('#t-title').textContent = s ? s.title + (exact ? '' : ' (Variant)') : 'Unregistered Screen';
    $('#t-id').textContent = s ? s.id + (exact ? '' : '~variant') : 'unregistered';
    $('#t-fid').textContent = s ? FID[s.fid || 'hifi'] : '';
    $('#t-src').textContent = s ? 'Source: ' + s.src : st.url;
    $('#solo').href = st.url;
    var f = famOf(s);
    $$('.ctl[data-ctl]').forEach(function (c) { var on = !!(f && f[c.dataset.ctl]); c.setAttribute('aria-disabled', !on); c.querySelectorAll('button,select').forEach(function (x) { x.disabled = !on; }); });
    $$('[data-role]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.role === st.role); });
    $$('[data-empty]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.empty === st.empty); });
    $$('[data-vp]').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.vp === st.vp); });
    $('#state').value = st.state;
    if (!f && !$('#hint').textContent) hint('This screen has no role, state or data variants. Pick another screen in the list.');
    if (window.ASP) ASP.show(exact || !m ? (s ? s.id : null) : s.id + '~variant', s);
  }
  function apply() {
    var s = byId[st.id], f = famOf(s); if (!f) return;
    goUrl(f.build(st.url));
  }
  $$('[data-role]').forEach(function (b) { b.addEventListener('click', function () { st.role = b.dataset.role; hint(''); apply(); }); });
  $$('[data-empty]').forEach(function (b) { b.addEventListener('click', function () { st.empty = b.dataset.empty; hint(''); apply(); }); });
  $('#state').addEventListener('change', function () { st.state = this.value; hint(''); apply(); });
  $$('[data-vp]').forEach(function (b) { b.addEventListener('click', function () { st.vp = +b.dataset.vp; size(); header(); setHash(); }); });
  function step(d) { var L = S.filter(inVer); if (!L.length) return; var i = L.findIndex(function (s) { return s.id === st.id; }); go(L[(i + d + L.length) % L.length].id); }
  $('#prev').addEventListener('click', function () { step(-1); });
  $('#next').addEventListener('click', function () { step(1); });

  // in-frame navigation (links inside the prototype) keeps the header in sync
  window.addEventListener('message', function (e) {
    if (!e.data || !e.data.asReview) return;
    var rel = e.data.href.replace(R.root, '');
    if (rel === st.url) return;
    st.url = rel; var m = R.match(e.data.href);
    if (m) { st.id = m.s.id; var s = m.s; if (s.role) st.role = s.role; }
    hint(''); header(); setHash(); renderNav($('#q').value);
  });

  // ---- viewport ----
  function size() {
    var avail = stage.clientWidth - 32, h = stage.clientHeight - 32;
    var sc = Math.min(1, avail / st.vp);
    wrap.style.width = st.vp + 'px'; wrap.style.height = Math.max(400, h / sc) + 'px';
    wrap.style.transform = sc < 1 ? 'scale(' + sc + ')' : '';
    wrap.style.marginBottom = sc < 1 ? (-(1 - sc) * Math.max(400, h / sc)) + 'px' : '';
    wrap.style.marginLeft = sc < 1 ? '0' : 'auto';
  }
  window.addEventListener('resize', size);
  document.addEventListener('keydown', function (e) { if (e.target.matches('input,select,textarea')) return; if (e.key === '[') step(-1); if (e.key === ']') step(1); });

  // ---- boot from hash: #/<id>?vp=390 or #/u/<url> ----
  function boot() {
    var h = location.hash.replace(/^#\//, ''), vp = /[?&]vp=(390|1280)/.exec(h), hv = /[?&]v=([\d.]+)/.exec(h);
    if (vp) st.vp = +vp[1]; if (hv) WS.ver = hv[1];
    h = h.replace(/\?.*$/, '');
    if (h.indexOf('u/') === 0) { st.url = decodeURIComponent(h.slice(2)); var m = R.match(R.root + st.url); if (m) st.id = m.s.id; load(); }
    else go(byId[h] ? h : S[0].id);
    size();
  }
  // ---- workspace: org → project → version (config/workspace.json, config/version.json) ----
  var WS = { org: null, proj: null, ver: null, def: '2.2.0', mock: false, inc: ['2.0.0', '2.2.0'] };
  window.AS_WS = WS;
  function inVer(s) { return !WS.mock && WS.inc.indexOf(s.ver || '2.0.0') >= 0; }
  function wsApply() {
    var o = WS.cfg.orgs.filter(function (x) { return x.id === WS.orgId; })[0] || WS.cfg.orgs[0]; WS.org = o; WS.mock = o.status === 'mocked';
    $('#ws-proj').innerHTML = o.projects.map(function (p) { return '<option value="' + p.id + '">' + p.name + '</option>'; }).join('');
    var p = o.projects.filter(function (x) { return x.id === WS.projId; })[0] || o.projects[0]; WS.proj = p; $('#ws-proj').value = p.id;
    $('#ws-ver').innerHTML = p.versions.map(function (v) { return '<option value="' + v.id + '">' + v.label + '</option>'; }).join('');
    var v = p.versions.filter(function (x) { return x.id === WS.ver; })[0] || p.versions[p.versions.length - 1]; WS.ver = v.id; WS.inc = v.includes; $('#ws-ver').value = v.id;
    $('#ws-org').value = o.id;
    $('#empty').hidden = !WS.mock; $('#frame-wrap').hidden = WS.mock; $('.controls').style.visibility = WS.mock ? 'hidden' : '';
    if (WS.mock) { $('#empty-t').textContent = p.name + ' · ' + v.label; $('#t-group').textContent = o.name; $('#t-title').textContent = p.name; $('#t-id').textContent = v.id; $('#t-fid').textContent = 'Placeholder'; $('#t-src').textContent = ''; hint(''); }
    $('#ver-badge').textContent = 'v' + v.id;
    localStorage.setItem('as.ws', JSON.stringify({ org: o.id, proj: p.id, ver: v.id }));
    if (window.ASR) ASR.setScope(o.id + '/' + p.id + '@' + v.id);
    renderNav($('#q').value);
    if (!WS.mock) { if (byId[st.id] && !inVer(byId[st.id])) go(S.filter(inVer)[0].id); else { setHash(); header(); } }
  }
  ['#ws-org', '#ws-proj', '#ws-ver'].forEach(function (sel, i) { $(sel).addEventListener('change', function () { if (i === 0) { WS.orgId = this.value; WS.projId = null; WS.ver = null; } if (i === 1) { WS.projId = this.value; WS.ver = null; } if (i === 2) WS.ver = this.value; wsApply(); }); });
  Promise.all([fetch('config/workspace.json').then(function (r) { return r.json(); }), fetch('config/version.json').then(function (r) { return r.json(); })]).then(function (r) {
    WS.cfg = r[0]; WS.def = r[1].version; var saved = {}; try { saved = JSON.parse(localStorage.getItem('as.ws')) || {}; } catch (e) {}
    WS.orgId = saved.org || r[0].default.org; WS.projId = saved.proj || r[0].default.project; if (!WS.ver) WS.ver = saved.ver || r[1].version;
    $('#app-ver').textContent = 'App Version ' + r[1].version + ' · Baseline ' + r[1].baseline;
    $('#ws-org').innerHTML = r[0].orgs.map(function (o) { return '<option value="' + o.id + '">' + o.name + (o.status === 'mocked' ? ' (Mocked)' : '') + '</option>'; }).join('');
    wsApply();
  }).catch(function () { WS.cfg = null; });
  boot();
})();
