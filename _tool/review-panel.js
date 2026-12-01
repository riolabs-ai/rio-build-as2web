/* Shell review panel: PIN sign-in, per-screen comment / request changes / approve, per version. Docs-site styling. */
(function () {
  var $ = function (s) { return document.querySelector(s); }, R = window.ASR, cur = null, curS = null;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var panel = $('#rv'), body = $('#rv-body');
  function open(on) { document.body.classList.toggle('rv-open', on); panel.hidden = !on; $('#rv-toggle').setAttribute('aria-expanded', on); localStorage.setItem('as.rv.open', on ? '1' : ''); if (on) draw(); setTimeout(function () { window.dispatchEvent(new Event('resize')); }, 0); }
  $('#rv-toggle').addEventListener('click', function () { open(panel.hidden); });
  $('#rv-close').addEventListener('click', function () { open(false); });
  var CLS = { approved: 'ok', partial: 'info', changes: 'warn', commented: 'info', none: 'mute' };
  function chip(s) { return '<span class="st ' + CLS[s.key] + '"><span aria-hidden="true">' + s.icon + '</span>' + esc(s.word) + '</span>'; }
  function who() {
    var w = R.who();
    $('#rv-who').innerHTML = w ? '<span class="st ok">● ' + esc(w.name) + '</span>' : '<span class="st mute">Not Signed In</span>';
  }
  function signin() {
    return '<form id="rv-signin" class="rv-card" autocomplete="off"><h3>Sign In to Review</h3><p class="small muted">Pick your name and enter your 4-digit review PIN. It’s a convenience gate, not security.</p>' +
      '<label class="l" for="rv-rid">Reviewer</label><select id="rv-rid">' + R.cfg.reviewers.map(function (r) { return '<option value="' + r.id + '">' + esc(r.name) + '</option>'; }).join('') + '</select>' +
      '<label class="l" for="rv-pin" style="margin-top:8px">PIN</label><input id="rv-pin" type="password" inputmode="numeric" pattern="[0-9]*" maxlength="4" autocomplete="off" placeholder="4 digits">' +
      '<p id="rv-err" class="small" style="color:#7f5219" hidden>◆ That PIN didn’t match. Try again.</p><button class="btn pri" type="submit" style="margin-top:10px;width:100%">Sign In</button></form>';
  }
  function draw() {
    who(); if (panel.hidden) return;
    var ws = window.AS_WS || {};
    if (ws.mock) { body.innerHTML = '<p class="empty">Nothing to review in this placeholder project.</p>'; return; }
    if (!cur) { body.innerHTML = '<p class="empty">Pick a screen.</p>'; return; }
    var base = cur.replace(/~variant$/, ''), e = R.entry(base), sum = R.summary(base), w = R.who();
    var h = '<div class="rv-card"><p class="small muted" style="margin:0">' + esc(curS ? curS.group : '') + '</p><h3 style="margin:2px 0">' + esc(curS ? curS.title : base) + '</h3><p class="small" style="margin:0 0 6px"><code>' + esc(cur) + '</code> · <code>' + esc(R.scope()) + '</code></p>' + chip(sum) +
      (cur !== base ? '<p class="small muted">You’re on a variant; notes go to <code>' + esc(base) + '</code>.</p>' : '') +
      '<table class="tbl small" style="margin-top:8px">' + R.cfg.reviewers.map(function (r) { var d = e.decisions[r.id]; return '<tr><td>' + esc(r.name) + '</td><td style="text-align:right">' + (d ? (d.status === 'approved' ? '<span class="st ok">✓ Approved</span>' : '<span class="st warn">✎ Changes Requested</span>') : '<span class="st mute">◌ Not Reviewed</span>') + '</td></tr>'; }).join('') + '</table>' +
      (curS && curS.src ? '<p class="small muted" style="margin:8px 0 0">Spec source: <code>' + esc(curS.src) + '</code></p>' : '') + (curS && curS.note ? '<p class="small" style="margin:6px 0 0">' + esc(curS.note) + '</p>' : '') + '</div>';
    h += docsCard(base) + followCard(base, w);
    h += '<div class="rv-card"><h3>Notes (' + e.comments.length + ')</h3>' + (e.comments.length ? e.comments.map(function (c) {
      var k = { comment: ['info', '💬 Comment'], 'change-request': ['warn', '✎ Change Request'], approval: ['ok', '✓ Approval'] }[c.kind] || ['mute', c.kind];
      return '<div class="rv-note' + (c.resolved ? ' done' : '') + '"><div class="small muted"><b>' + esc(R.name(c.by)) + '</b> · ' + new Date(c.at).toLocaleString() + ' <span class="st ' + k[0] + '">' + k[1] + '</span>' + (c.resolved ? ' <span class="st ok">✓ Resolved</span>' : '') + '</div><div>' + esc(c.text) + '</div>' + (!c.resolved && w ? '<button class="linkbtn small" data-resolve="' + c.id + '">Mark Resolved</button>' : '') + '</div>';
    }).join('') : '<p class="small muted">No notes yet.</p>') + '</div>';
    if (!w) h += signin();
    else h += '<div class="rv-card"><label class="l" for="rv-text">Your Note</label><textarea id="rv-text" rows="3" placeholder="What should change, or why it works."></textarea>' +
      '<div class="row" style="margin-top:8px"><button class="btn" data-act="comment">💬 Comment</button><button class="btn" data-act="changes">✎ Request Changes</button><button class="btn pri" data-act="approved">✓ Approve</button></div>' +
      '<p class="small muted" style="margin:8px 0 0">Saved in this browser. <a href="studio/review.html" data-hub>Export from the Review Hub</a> to share. <button class="linkbtn small" id="rv-out">Sign Out</button></p></div>';
    body.innerHTML = h;
  }
  // ---- 2.3.0: Spec and Docs for this screen (reviewer-only build docs) and doc follow-ups ----
  var DM = null; fetch('config/docs-map.json').then(function (r) { return r.json(); }).then(function (d) { DM = d; draw(); }).catch(function () {});
  function docsCard(id) {
    var m = DM && DM.screens[id]; if (!m) return '';
    var li = function (href, label, ext, inShell) { return '<li><a href="' + esc(href) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + (inShell ? ' data-shell="' + esc(inShell) + '"' : '') + '>' + esc(label) + (ext ? ' ↗' : '') + '</a></li>'; };
    var h = '<div class="rv-card"><h3>Spec and Docs</h3><p class="small muted" style="margin:0 0 6px">Reviewer-only. Members see only in-context help.</p><ul class="small rv-links">';
    h += '<li><span class="muted">Spec Source</span> <code>' + esc(m.spec) + '</code></li>';
    m.docs.forEach(function (d) { h += li(d.url, d.kind + ' · ' + d.title, true); });
    if (!m.docs.length) h += '<li><span class="st warn">◆ No Guide Yet</span> <span class="muted">(listed in Studio › Docs as a gap)</span></li>';
    m.flows.forEach(function (f) { h += li('#/st-flow-' + f, 'Flow · ' + f, false, 'st-flow-' + f); });
    if (m.settings.length) h += li('#/st-settings-system', 'Settings · ' + m.settings.length + ' (' + m.settings.slice(0, 3).join(', ') + (m.settings.length > 3 ? '…' : '') + ')', false, 'st-settings-system');
    if (m.decisions.length) h += '<li><span class="muted">Decisions</span> ' + m.decisions.map(esc).join(', ') + '</li>';
    return h + '</ul><p class="small" style="margin:6px 0 0"><a href="#/st-docs" data-shell="st-docs">All Docs and the Screens They Describe →</a></p></div>';
  }
  function followCard(id, w) {
    if (!R.isApprovedChange || !R.isApprovedChange(id)) return '<div class="rv-card"><h3>Doc Follow-Ups</h3><p class="small muted" style="margin:0">Opens automatically when this screen is an approved change (both reviewers approve after a change request). The version bump waits until every follow-up is done.</p></div>';
    var f = R.followups(id), open = f.filter(function (x) { return !x.done; }).length;
    return '<div class="rv-card"><h3>Doc Follow-Ups <span class="st ' + (open ? 'warn' : 'ok') + '">' + (open ? '◆ ' + open + ' Open' : '✓ All Done') + '</span></h3><ul class="small rv-fu">' + f.map(function (x) {
      return '<li><label><input type="checkbox" data-fu="' + x.key + '"' + (x.done ? ' checked' : '') + (w ? '' : ' disabled') + '> <b>' + esc(x.label) + '</b></label><div class="muted">' + esc(x.where) + (x.done ? ' · ✓ ' + esc(R.name(x.done.by)) : '') + '</div></li>'; }).join('') + '</ul></div>';
  }
  body.addEventListener('change', function (e) { var c = e.target.closest('[data-fu]'); if (c && cur) R.setFollowup(cur.replace(/~variant$/, ''), c.getAttribute('data-fu'), c.checked); });
  body.addEventListener('click', function (e) { var a = e.target.closest('[data-shell]'); if (a) { e.preventDefault(); location.hash = '#/' + a.getAttribute('data-shell'); } });
  body.addEventListener('submit', function (e) {
    if (e.target.id !== 'rv-signin') return; e.preventDefault();
    if (R.signIn($('#rv-rid').value, $('#rv-pin').value)) { draw(); } else { $('#rv-err').hidden = false; $('#rv-pin').value = ''; $('#rv-pin').focus(); }
  });
  body.addEventListener('click', function (e) {
    var a = e.target.closest('[data-act]'), base = cur && cur.replace(/~variant$/, '');
    if (a) { var t = $('#rv-text').value, k = a.getAttribute('data-act'); if (k === 'comment') { if (!t.trim()) { $('#rv-text').focus(); return; } R.comment(base, 'comment', t); } else R.decide(base, k, t); return; }
    var rs = e.target.closest('[data-resolve]'); if (rs) R.resolveComment(base, rs.getAttribute('data-resolve'));
    if (e.target.closest('#rv-out')) R.signOut();
    if (e.target.closest('[data-hub]')) { e.preventDefault(); location.hash = '#/st-review'; }
  });
  window.addEventListener('as:review', draw); window.addEventListener('storage', draw);
  window.addEventListener('message', function (e) { if (e.data && e.data.asReviewOpen) open(true); });
  window.ASP = { show: function (id, s) { cur = id; curS = s; draw(); } };
  R.ready.then(function () { if (localStorage.getItem('as.rv.open')) open(true); draw(); });
})();
