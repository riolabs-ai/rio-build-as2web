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
