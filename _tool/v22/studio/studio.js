/* Studio pages: Review Hub, Tokens, Flows, Flow, Emails, Release. Everything reads plain JSON from the repo. */
(function () {
  var page = document.body.getAttribute('data-page'), $ = function (s, r) { return (r || document).querySelector(s); };
  var ROOT = '../';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function J(p) { return fetch(ROOT + p).then(function (r) { if (!r.ok) { var x = new Error('nf'); x.path = p; throw x; } return r.json(); }); }
  function toast(m) { var t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); t.textContent = m; document.body.appendChild(t); setTimeout(function () { t.remove(); }, 2600); }
  function dl(name, obj) { var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(obj, null, 1)], { type: 'application/json' })); a.download = name; a.click(); }
  var CLS = { approved: 'ok', partial: 'info', changes: 'warn', commented: 'info', none: 'mute' };
  function st(sum) { return '<span class="st ' + CLS[sum.key] + '"><span aria-hidden="true">' + sum.icon + '</span>' + esc(sum.word) + '</span>'; }
  J('config/version.json').then(function (v) { document.querySelectorAll('[data-version]').forEach(function (e) { e.textContent = 'v' + v.version; }); }).catch(function () {});
  function shellLink(id) { return ROOT + 'index.html#/' + id; }

  // ---------------- tokens ----------------
  if (page === 'tokens') {
    var AS = window.AS, files, usage = {};
    Promise.all([AS.loadTokens(), J('studio/token-usage.json').catch(function () { return {}; })]).then(function (r) { files = AS.tokenFiles || []; usage = r[1]; draw(); preview(); });
    function editor(t) {
      var ov = AS.overrides(), has = Object.prototype.hasOwnProperty.call(ov, t.key), v = has ? ov[t.key] : t.value, id = 'tk-' + t.key.replace(/\W/g, '-');
      if (t.locked) return '<span class="mono">' + esc(Array.isArray(v) ? v.map(function (x) { return x.label || x; }).join(' · ') : v) + '</span><div class="small muted">🔒 Owned by ' + (t.owner === 'pm' ? 'PM (Hermes)' : 'CPO') + '. Propose a change in review.</div>';
      if (t.type === 'enum' || t.type === 'lexicon') return '<textarea id="' + id + '" data-key="' + esc(t.key) + '" data-json rows="3" aria-label="' + esc(t.key) + '">' + esc(JSON.stringify(v)) + '</textarea>';
      if (t.type === 'number') return '<input id="' + id + '" type="number" data-key="' + esc(t.key) + '" value="' + esc(v) + '" aria-label="' + esc(t.key) + '">';
      return '<input id="' + id + '" data-key="' + esc(t.key) + '" value="' + esc(v) + '" aria-label="' + esc(t.key) + '" style="width:100%">';
    }
    function draw() {
      var q = ($('#tq').value || '').toLowerCase(), lv = $('#tl').value, sc = $('#ts').value, ov = AS.overrides(), html = '', n = 0;
      files.forEach(function (f) {
        if (lv && f.level !== lv) return;
        var rows = f.tokens.filter(function (t) { return (!sc || t.scope.indexOf(sc) >= 0) && (!q || (t.key + ' ' + t.description + ' ' + JSON.stringify(t.value)).toLowerCase().indexOf(q) >= 0); });
        if (!rows.length) return; n += rows.length;
        html += '<h2 style="margin-top:18px">' + esc(f.level[0].toUpperCase() + f.level.slice(1)) + ' <span class="muted small">· ' + esc(f.description) + '</span></h2><div class="card scroll"><table class="tbl"><thead><tr><th>Token</th><th style="min-width:240px">Value</th><th>Used In</th></tr></thead><tbody>' +
          rows.map(function (t) {
            var has = Object.prototype.hasOwnProperty.call(ov, t.key), u = usage[t.key] || [];
            return '<tr><td style="min-width:220px"><code>{{' + esc(t.key) + '}}</code><div class="small muted">' + esc(t.description) + '</div><div class="row small" style="margin-top:4px"><span class="st mute">' + esc(t.type) + '</span>' + (t.decision ? '<span class="st warn">◐ PM Open</span>' : '') + (has ? '<span class="st info">✎ Overridden</span> <button class="btn" style="height:26px" data-reset="' + esc(t.key) + '">Reset</button>' : '') + '</div></td>' +
              '<td>' + editor(t) + (t.type === 'pattern' ? '<div class="small muted" style="margin-top:4px">Preview: <strong data-pv="' + esc(t.key) + '"></strong></div>' : '') + '</td><td class="small">' + (u.length ? u.slice(0, 4).map(esc).join('<br>') + (u.length > 4 ? '<br>+' + (u.length - 4) + ' more' : '') : '<span class="muted">—</span>') + '</td></tr>';
          }).join('') + '</tbody></table></div>';
      });
      $('#tlist').innerHTML = html || '<p class="empty">No token matches.</p>'; $('#tcount').textContent = n + ' Tokens'; pv();
    }
    function pv() { document.querySelectorAll('[data-pv]').forEach(function (e) { e.textContent = AS.resolve('{{' + e.getAttribute('data-pv') + '}}'); }); }
    function preview() {
      var R = AS.resolve, st0 = (AS.val('enum.relationship_state') || []).filter(function (s) { return ['draft', 'invited', 'live', 'paused'].indexOf(s.id) >= 0; });
      $('#tprev').innerHTML = '<p class="small muted">Relationship Card</p><div class="card" style="padding:12px"><div class="k">' + esc(R('{{user.display_relationship_name}}')) + '</div><div class="small muted">' + esc(R('{{display.with_line}}')) + '</div></div>' +
        '<p class="small muted" style="margin-top:12px">Status Words</p><div class="row">' + st0.map(function (s) { return '<span class="st ' + ({ synch: 'ok', status: 'info', 'small-gap': 'warn', neutral: 'mute', billing: 'ok' }[s.tone] || 'mute') + '">' + esc(s.icon) + ' ' + esc(s.label) + '</span>'; }).join('') + '</div>' +
        '<p class="small muted" style="margin-top:12px">Micro-Copy</p><ul class="small" style="padding-left:18px;margin:0">' + ['{{copy.sealed}}', '{{copy.trial_starts}}', '{{copy.then_price}}', '{{copy.nothing_lost}}', '{{user.greeting}}'].map(function (k) { return '<li>' + esc(R(k)) + '</li>'; }).join('') + '</ul>' +
        '<p class="small muted" style="margin-top:12px">Email Subjects</p><ul class="small" style="padding-left:18px;margin:0">' + ['{{initiator.first}} invited you to a {{template.name}} assessment', '{{counterparty.first}} joined — your assessment can start', 'Your free trial ends {{trial.end_date}}'].map(function (k) { return '<li>' + esc(R(k)) + '</li>'; }).join('') + '</ul>';
    }
    document.addEventListener('input', function (e) {
      var k = e.target.getAttribute('data-key'); if (!k) return;
      var v = e.target.value;
      if (e.target.hasAttribute('data-json')) { try { v = JSON.parse(v); e.target.style.borderColor = ''; } catch (x) { e.target.style.borderColor = '#d96a00'; return; } }
      if (e.target.type === 'number') v = +v;
      AS.setOverride(k, v); pv(); preview();
    });
    document.addEventListener('change', function (e) { if (e.target.getAttribute('data-key')) draw(); });
    ['#tq', '#tl', '#ts'].forEach(function (s) { $(s).addEventListener('input', draw); });
    document.addEventListener('click', function (e) {
      var r = e.target.closest('[data-reset]'); if (r) { AS.setOverride(r.getAttribute('data-reset'), undefined); draw(); preview(); }
      if (e.target.closest('#texport')) dl('tokens-user-overrides.json', { $schema: './registry.schema.json', level: 'user', version: '2.2.0', description: 'Overrides exported from Studio · Tokens', tokens: Object.keys(AS.overrides()).map(function (k) { var b = AS.tokensMap()[k] || {}; return { key: k, type: b.type || 'pattern', value: AS.overrides()[k], description: b.description || '', scope: b.scope || [], owner: 'user' }; }) });
      if (e.target.closest('#treset')) { localStorage.removeItem('as.tokens.user.v1'); draw(); preview(); toast('All Overrides Cleared'); }
      var p = e.target.closest('[data-preset]'); if (p) { AS.setOverride('display.relationship_name', p.getAttribute('data-preset')); draw(); preview(); toast('Name Pattern Applied Everywhere'); }
    });
    $('#timport').addEventListener('change', function () {
      var f = this.files[0]; if (!f) return; f.text().then(function (t) { var o = JSON.parse(t); (o.tokens || []).forEach(function (x) { AS.setOverride(x.key, x.value); }); draw(); preview(); toast((o.tokens || []).length + ' Tokens Imported'); }).catch(function () { toast('That File Isn’t a Token File'); });
    });
  }

  // ---------------- flows index ----------------
  if (page === 'flows') {
    ASR.ready.then(function () { return J('flows/index.json'); }).then(function (ix) {
      $('#flist').innerHTML = ix.flows.map(function (f) { var s = ASR.summary('st-flow-' + f.id); return '<a class="card" style="text-decoration:none;color:inherit;display:block" href="flow.html?id=' + f.id + '"><div class="row sp"><h3>' + esc(f.name) + '</h3>' + st(s) + '</div><p class="small muted" style="margin:0">' + esc(f.owner) + '</p><p class="small" style="margin:8px 0 0"><code>flows/' + f.id + '.json</code></p></a>'; }).join('');
    });
  }
  // ---------------- one flow ----------------
  if (page === 'flow') {
    var fid = new URLSearchParams(location.search).get('id') || 'create-relationship', CK = 'as.flowcfg.v1', TK = 'as.flowtests.v1';
    var cfgAll = JSON.parse(localStorage.getItem(CK) || '{}'), testsAll = JSON.parse(localStorage.getItem(TK) || '{}');
    J('flows/' + fid + '.json').then(function (f) {
      document.title = f.name + ' · Flow · AlignSynch Studio';
      var by = {}; f.steps.forEach(function (s) { by[s.id] = s; });
      var cfg = cfgAll[fid] = cfgAll[fid] || {};
      function cval(p) { return Object.prototype.hasOwnProperty.call(cfg, p.key) ? cfg[p.key] : p.default; }
      $('#fhead').innerHTML = '<p class="pill" style="display:inline-block">Flow Routine · SOP</p><h1>' + esc(f.name) + '</h1><p class="lede">' + esc(f.purpose) + '</p><div class="row small"><span class="st info">▶ ' + esc(f.trigger) + '</span><span class="st mute">Owner: ' + esc(f.owner) + '</span><span class="st mute">v' + esc(f.version) + '</span><a href="../flows/' + fid + '.json">JSON</a> · <a href="../flows/diagrams/' + fid + '.mmd">Mermaid</a> · <a href="../flows/diagrams/' + fid + '.svg">SVG</a></div>';
      $('#fdiag').innerHTML = '<img src="../flows/diagrams/' + fid + '.svg" alt="Diagram of the ' + esc(f.name) + ' flow">';
      $('#fcfg').innerHTML = f.config.map(function (p) {
        var v = cval(p), id = 'c-' + p.key, inp;
        if (p.locked) inp = '<span class="mono">' + esc(v) + '</span> <span class="st mute">🔒 PM</span>';
        else if (p.type === 'boolean') inp = '<select id="' + id + '" data-c="' + p.key + '" data-t="bool"><option value="true"' + (v ? ' selected' : '') + '>On</option><option value="false"' + (!v ? ' selected' : '') + '>Off</option></select>';
        else if (p.type === 'number') inp = '<input id="' + id + '" type="number" data-c="' + p.key + '" data-t="num" value="' + esc(v) + '" style="width:110px">';
        else inp = '<input id="' + id + '" data-c="' + p.key + '" data-t="' + (Array.isArray(p.default) ? 'json' : 'str') + '" value="' + esc(Array.isArray(v) ? JSON.stringify(v) : v) + '" style="width:100%">';
        var res = typeof v === 'string' && window.AS && window.AS.resolve ? window.AS.resolve(v) : '';
        return '<div style="margin-bottom:10px"><label class="l" for="' + id + '">' + esc(p.label) + '</label>' + inp + (res && res !== v ? ' <span class="small muted">= ' + esc(res) + '</span>' : '') + (p.help ? '<div class="small muted">' + esc(p.help) + '</div>' : '') + '</div>';
      }).join('') + '<div class="row"><button class="btn" id="cexp">Export Config JSON</button><button class="btn" id="creset">Reset</button></div>';
      document.addEventListener('change', function (e) { var k = e.target.getAttribute('data-c'); if (!k) return; var t = e.target.getAttribute('data-t'), v = e.target.value; if (t === 'bool') v = v === 'true'; if (t === 'num') v = +v; if (t === 'json') { try { v = JSON.parse(v); } catch (x) { return; } } cfg[k] = v; localStorage.setItem(CK, JSON.stringify(cfgAll)); toast('Saved'); });
      document.addEventListener('click', function (e) {
        if (e.target.closest('#cexp')) { var o = JSON.parse(JSON.stringify(f)); o.config.forEach(function (p) { p.value = cval(p); }); dl(fid + '.config.json', { flow: fid, version: f.version, config: o.config.reduce(function (a, p) { a[p.key] = p.value; return a; }, {}) }); }
        if (e.target.closest('#creset')) { cfgAll[fid] = {}; localStorage.setItem(CK, JSON.stringify(cfgAll)); location.reload(); }
      });
      function link(s) { return (s.screen ? '<a href="' + shellLink(s.screen) + '" target="_top">' + esc(s.screen) + '</a>' : '') + (s.email ? (s.screen ? ' · ' : '') + '✉ <a href="../emails/' + s.email + '.html">' + esc(s.email) + '</a>' : ''); }
      $('#fsteps').innerHTML = '<table class="tbl"><thead><tr><th>Step</th><th>Type</th><th>Opens</th><th>Next</th></tr></thead><tbody>' + f.steps.map(function (s) { return '<tr><td class="k">' + esc(s.label) + '</td><td><span class="st mute">' + esc(s.type) + '</span></td><td class="small">' + (link(s) || '—') + '</td><td class="small">' + s.next.map(function (n) { return esc(by[n.to].label) + (n.when ? ' <span class="muted">(' + esc(n.when) + ')</span>' : ''); }).join('<br>') + '</td></tr>'; }).join('') + '</tbody></table>';
      var cur = f.steps[0].id, hist = [];
      function sim() {
        var s = by[cur];
        $('#fsim').innerHTML = '<div class="sim"><p class="small muted" style="margin:0">Step ' + (hist.length + 1) + ' · ' + esc(s.type) + '</p><p class="k" style="margin:2px 0 6px">' + esc(s.label) + '</p><p class="small" style="margin:0 0 8px">' + (link(s) || '<span class="muted">No screen or email</span>') + '</p><div class="row">' +
          (s.next.length ? s.next.map(function (n, i) { return '<button class="btn' + (i === 0 ? ' pri' : '') + '" data-go="' + n.to + '">' + esc(n.when ? n.when : 'Next') + ' → ' + esc(by[n.to].label) + '</button>'; }).join('') : '<span class="st ok">✓ Flow Complete</span>') +
          '<button class="btn" data-restart>Restart</button></div></div>' + (hist.length ? '<p class="small muted" style="margin-top:10px">Path so far: ' + hist.map(function (h) { return esc(by[h].label); }).join(' → ') + '</p>' : '');
      }
      document.addEventListener('click', function (e) { var g = e.target.closest('[data-go]'); if (g) { hist.push(cur); cur = g.getAttribute('data-go'); sim(); } if (e.target.closest('[data-restart]')) { cur = f.steps[0].id; hist = []; sim(); } });
      sim();
      var A = f.artifacts || {};
      $('#fart').innerHTML = Object.keys(A).map(function (k) { return '<p class="small" style="margin:0 0 8px"><span class="k">' + esc(k[0].toUpperCase() + k.slice(1)) + ':</span> ' + A[k].map(function (x) { return k === 'screens' ? '<a href="' + shellLink(x) + '" target="_top">' + esc(x) + '</a>' : k === 'emails' ? '<a href="../emails/' + x + '.html">' + esc(x) + '</a>' : k === 'tokens' ? '<code>{{' + esc(x) + '}}</code>' : '<code>' + esc(x) + '</code>'; }).join(', ') + '</p>'; }).join('');
      var tv = testsAll[fid] = testsAll[fid] || {};
      $('#ftests').innerHTML = (f.tests || []).length ? f.tests.map(function (t, i) { return '<label style="display:flex;gap:8px;margin-bottom:8px" class="small"><input type="checkbox" data-test="' + i + '"' + (tv[i] ? ' checked' : '') + ' style="min-height:0"><span><b>Given</b> ' + esc(t.given) + ', <b>when</b> ' + esc(t.when) + ', <b>then</b> ' + esc(t.then) + '.</span></label>'; }).join('') : '<p class="small muted">No acceptance tests yet. Add them in flows/' + fid + '.json.</p>';
      document.addEventListener('change', function (e) { var i = e.target.getAttribute('data-test'); if (i != null) { tv[i] = e.target.checked; localStorage.setItem(TK, JSON.stringify(testsAll)); } });
    }).catch(function (err) { if (err && !(err instanceof SyntaxError) && err.message !== 'nf') setTimeout(function () { throw err; }); $('#fhead').innerHTML = '<h1>Flow Not Found</h1><p class="lede">There is no flow called <code>' + esc(fid) + '</code>. <a href="flows.html">See All Flows</a>.</p>'; });
  }

  // ---------------- emails ----------------
  if (page === 'emails') {
    J('emails/emails.json').then(function (o) {
      var E = o.emails, sel = E[0].id, w = 600;
      function list() {
        var aud = $('#eaud').value, groups = {};
        E.filter(function (e) { return !aud || e.audience === aud; }).forEach(function (e) { (groups[e.group] = groups[e.group] || []).push(e); });
        $('#elist').innerHTML = Object.keys(groups).map(function (g) { return '<h3 style="margin-top:12px">' + esc(g) + '</h3>' + groups[g].map(function (e) { return '<button class="btn" style="width:100%;justify-content:space-between;margin-bottom:4px' + (e.id === sel ? ';border-color:var(--accent);background:var(--surface-2)' : '') + '" data-e="' + e.id + '"><span>' + esc(e.name) + '</span><span class="st ' + (e.audience === 'counterparty' ? 'info' : e.audience === 'initiator' ? 'ok' : 'mute') + '">' + esc(e.audience) + '</span></button>'; }).join(''); }).join('');
      }
      function show() {
        var e = E.filter(function (x) { return x.id === sel; })[0];
        $('#emeta').innerHTML = '<div class="row sp"><h2 style="margin:0">' + esc(e.name) + '</h2><span class="row" style="gap:6px">' + (e.opens ? '<a class="btn" href="' + shellLink(e.opens) + '" target="_top" title="The screen the button opens">Opens: ' + esc(e.opens) + ' →</a>' : '') + '<a class="btn" href="' + shellLink('em-' + e.id) + '" target="_top">Review This Email</a></span></div><table class="tbl small" style="margin-top:8px"><tr><td class="muted">Subject</td><td><code>' + esc(e.subject) + '</code></td></tr><tr><td class="muted">Preheader</td><td><code>' + esc(e.preheader) + '</code></td></tr><tr><td class="muted">Sent To</td><td>' + esc(e.audience) + '</td></tr><tr><td class="muted">When</td><td>' + esc(e.trigger) + '</td></tr><tr><td class="muted">Flow</td><td><a href="flow.html?id=' + e.flow + '">' + esc(e.flow) + '</a></td></tr></table>';
        $('#eframe').src = '../emails/' + e.id + '.html'; $('#eframe').style.width = w + 'px';
      }
      list(); show();
      document.addEventListener('click', function (ev) { var b = ev.target.closest('[data-e]'); if (b) { sel = b.getAttribute('data-e'); list(); show(); } var v = ev.target.closest('[data-w]'); if (v) { w = +v.getAttribute('data-w'); show(); } });
      $('#eaud').addEventListener('change', list);
      $('#ecount').textContent = E.length + ' Emails';
    });
  }

  // ---------------- review hub ----------------
  if (page === 'review') {
    var S = window.AS_SCREENS || [];
    ASR.ready.then(function () {
      var v = ASR.scope().split('@')[1];
      function rows() {
        var inc = (function () { var w = ASR.cfg.workspace, out = null; try { w.orgs[0].projects[0].versions.forEach(function (x) { if (x.id === v) out = x.includes; }); } catch (e) {} return out || ['2.0.0', '2.2.0', '2.3.0']; })(), fs = $('#rf').value, fg = $('#rg').value;
        var list = S.filter(function (s) { return inc.indexOf(s.ver || '2.0.0') >= 0 && (!fg || s.group === fg); });
        var counts = { approved: 0, partial: 0, changes: 0, commented: 0, none: 0 };
        list.forEach(function (s) { counts[ASR.summary(s.id).key]++; });
        $('#rsum').innerHTML = [['approved', '✓', 'Approved by Both'], ['partial', '◐', 'Approved by One'], ['changes', '✎', 'Changes Requested'], ['commented', '💬', 'Comments Only'], ['none', '◌', 'Not Reviewed']].map(function (x) { return '<div class="card" style="padding:12px"><div class="small muted">' + x[1] + ' ' + x[2] + '</div><div style="font-size:24px;font-weight:700">' + counts[x[0]] + '</div></div>'; }).join('');
        var shown = list.filter(function (s) { return !fs || ASR.summary(s.id).key === fs; });
        $('#rtab').innerHTML = '<table class="tbl"><thead><tr><th>Screen</th><th>Status</th>' + ASR.cfg.reviewers.map(function (r) { return '<th>' + esc(r.name) + '</th>'; }).join('') + '<th>Open Notes</th></tr></thead><tbody>' + shown.map(function (s) {
          var e = ASR.entry(s.id), sm = ASR.summary(s.id);
          return '<tr><td><a href="' + shellLink(s.id) + '" target="_top" class="k">' + esc(s.title) + '</a><div class="small muted"><code>' + esc(s.id) + '</code> · ' + esc(s.group) + (s.ver && s.ver !== '2.0.0' ? ' · <span class="st info">New in ' + esc(s.ver) + '</span>' : '') + '</div></td><td>' + st(sm) + '</td>' +
            ASR.cfg.reviewers.map(function (r) { var d = e.decisions[r.id]; return '<td class="small">' + (d ? (d.status === 'approved' ? '<span class="st ok">✓ Approved</span>' : '<span class="st warn">✎ Changes</span>') : '<span class="muted">—</span>') + '</td>'; }).join('') + '<td>' + sm.open + '</td></tr>';
        }).join('') + '</tbody></table>' + (shown.length ? '' : '<p class="empty">Nothing matches.</p>');
        var reqs = [];
        list.forEach(function (s) { ASR.entry(s.id).comments.forEach(function (c) { if (!c.resolved && c.kind !== 'approval') reqs.push({ s: s, c: c }); }); });
        $('#rreq').innerHTML = reqs.length ? reqs.map(function (x) { return '<div style="border-bottom:1px solid var(--line);padding:8px 0"><div class="small muted"><a href="' + shellLink(x.s.id) + '" target="_top">' + esc(x.s.id) + '</a> · ' + esc(ASR.name(x.c.by)) + ' · ' + new Date(x.c.at).toLocaleString() + ' · ' + (x.c.kind === 'change-request' ? '<span class="st warn">✎ Change Request</span>' : '<span class="st info">💬 Comment</span>') + '</div><div>' + esc(x.c.text) + '</div></div>'; }).join('') : '<p class="small muted">No open notes. Change requests from every reviewer pool here for the next version.</p>';
        var g = ASR.gate(); var fu = $('#rfu');
        if (fu) fu.innerHTML = '<p>' + (g.changes.length ? (g.ready ? '<span class="st ok">✓ Version Bump Allowed</span> All doc follow-ups are done for ' + g.changes.length + ' approved change(s).' : '<span class="st warn">◆ Version Bump Blocked</span> ' + g.open + ' open doc follow-up(s) across ' + g.changes.length + ' approved change(s).') : '<span class="st mute">◌ No Approved Changes Yet</span> When both reviewers approve a screen after a change request, or approve a setting, its five doc follow-ups appear here.') + '</p>' +
          (g.changes.length ? '<div class="scroll"><table class="tbl small"><thead><tr><th>Approved Change</th>' + ASR.FOLLOWUPS.map(function (x) { return '<th title="' + esc(x.where) + '">' + esc(x.label) + '</th>'; }).join('') + '</tr></thead><tbody>' + g.changes.map(function (c) {
            var link = '<a href="' + shellLink(c.id.indexOf('setting:') === 0 ? 'st-settings-system' : c.id) + '" target="_top"><code>' + esc(c.id) + '</code></a>';
            return '<tr><td>' + link + '</td>' + c.followups.map(function (x) { return '<td><label><input type="checkbox" data-fu="' + esc(c.id) + '|' + x.key + '"' + (x.done ? ' checked' : '') + (ASR.who() ? '' : ' disabled') + '> ' + (x.done ? '✓ Done' : '◌ Open') + '</label></td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div>' : '');
        $('#rscope').textContent = ASR.scope();
        var w = ASR.who(); $('#rwho').innerHTML = w ? 'Signed in as <b>' + esc(w.name) + '</b> <button class="btn" id="rout" style="height:28px">Sign Out</button>' : '<a class="btn pri" href="' + ROOT + 'index.html#/st-review" target="_top">Sign In to Review</a>';
      }
      var groups = []; S.forEach(function (s) { if (groups.indexOf(s.group) < 0) groups.push(s.group); });
      $('#rg').innerHTML = '<option value="">All Groups</option>' + groups.map(function (g) { return '<option>' + esc(g) + '</option>'; }).join('');
      ['#rf', '#rg'].forEach(function (s) { $(s).addEventListener('change', rows); });
      document.addEventListener('click', function (e) {
        if (e.target.closest('#rexp')) { var n = ASR.download(); toast('Saved ' + n + '. Commit it under reviews/' + v + '/'); }
        if (e.target.closest('#rload')) ASR.loadCommitted(v).then(function (f) { f = f.filter(Boolean); toast(f.length ? 'Pooled ' + f.length + ' Committed Files' : 'No Committed Files Listed in reviews/' + v + '/index.json'); rows(); });
        if (e.target.closest('#rout')) { ASR.signOut(); rows(); }
      });
      document.addEventListener('change', function (e) { var c = e.target.closest('[data-fu]'); if (c) { var p = c.getAttribute('data-fu').split('|'); ASR.setFollowup(p[0], p[1], c.checked); } });
      $('#rimp').addEventListener('change', function () { Array.from(this.files).forEach(function (f) { f.text().then(function (t) { try { var n = ASR.merge(JSON.parse(t)); toast('Merged ' + f.name + ' · ' + n + ' New Notes'); rows(); } catch (x) { toast('Not a Review File: ' + f.name); } }); }); });
      window.addEventListener('as:review', rows); window.addEventListener('storage', rows);
      rows();
    });
  }

  // ---------------- release ----------------
  if (page === 'release') {
    Promise.all([J('config/version.json'), fetch(ROOT + 'CHANGELOG.md').then(function (r) { return r.text(); }).catch(function () { return ''; })]).then(function (r) {
      var v = r[0];
      $('#rv').innerHTML = '<table class="tbl"><tr><td class="muted">Version</td><td class="k">' + esc(v.version) + '</td></tr><tr><td class="muted">Baseline</td><td>' + esc(v.baseline) + '</td></tr><tr><td class="muted">Channel</td><td>' + esc(v.channel) + '</td></tr><tr><td class="muted">Next Patch</td><td>' + esc(v.next_patch) + '</td></tr><tr><td class="muted">Deploy</td><td>' + esc(v.deploy.repo) + ' · ' + esc(v.deploy.host) + ' (' + esc(v.deploy.mode) + ') · <span class="st warn">◷ ' + esc(v.deploy.status) + '</span></td></tr></table>';
      $('#rlog').textContent = r[1].split('\n').slice(0, 60).join('\n');
      ASR.ready.then(function () { var g = ASR.gate(); var el = $('#rgate'); if (el) el.innerHTML = (g.ready ? '<p><span class="st ok">✓ Bump Allowed</span></p>' : '<p><span class="st warn">◆ Bump Blocked</span></p>') + '<p class="small">' + g.changes.length + ' approved change(s) · ' + g.open + ' open doc follow-up(s) in <code>' + esc(ASR.scope()) + '</code>, from this browser plus any pooled review files. Close them in the Review Hub, then bump <code>config/version.json</code>.</p><p class="small muted">Rule: <code>config/release-gate.json</code></p>'; });
    });
  }
})();

/* ---------------- 2.3.0: scoped settings dashboard and docs index ---------------- */
(function () {
  var page = document.body.getAttribute('data-page'), $ = function (s, r) { return (r || document).querySelector(s); };
  var ROOT = '../';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function shellLink(id) { return ROOT + 'index.html#/' + id; }
  function toast(m) { var t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); t.textContent = m; document.body.appendChild(t); setTimeout(function () { t.remove(); }, 2600); }
  function fmt(v) { return typeof v === 'boolean' ? (v ? 'On' : 'Off') : Array.isArray(v) ? v.join(', ') : String(v); }
  var CLS = { approved: 'ok', partial: 'info', changes: 'warn', commented: 'info', none: 'mute' };
  if (page === 'settings') {
    var scope = document.body.getAttribute('data-scope');
    Promise.all([fetch(ROOT + 'config/settings.json').then(function (r) { return r.json(); }), ASR.ready]).then(function (r) {
      var cfg = r[0], ST = cfg.statuses, sc = cfg.scopes.filter(function (x) { return x.id === scope; })[0];
      $('#sscope').innerHTML = '<p class="lede" style="margin:0">' + esc(sc.desc) + '</p><p class="small muted" style="margin:6px 0 0"><b>Who:</b> ' + esc(sc.who) + ' · <b>Editable By:</b> ' + esc(sc.editable_by) + '</p>';
      function stc(k) { return k === 'locked' ? 'mute' : k === 'approved' ? 'ok' : 'info'; }
      function draw() {
        var q = ($('#sq').value || '').toLowerCase(), fs = $('#sf').value, w = ASR.who();
        var mine = cfg.settings.filter(function (x) { return x.scope === scope; });
        var list = mine.filter(function (x) { return (!q || (x.key + ' ' + x.label + ' ' + (x.decision_ref || '') + ' ' + x.group).toLowerCase().indexOf(q) >= 0) && (!fs || x.status === fs || (fs === 'changed' && x.changed_in_2_3) || (fs === 'pm' && x.decision_ref)); });
        var counts = { proposed: 0, approved: 0, locked: 0 }; mine.forEach(function (x) { counts[x.status]++; });
        $('#scount').innerHTML = ['proposed', 'approved', 'locked'].map(function (k) { return '<span class="st ' + stc(k) + '">' + ST[k].icon + ' ' + counts[k] + ' ' + ST[k].word + '</span>'; }).join(' ');
        var groups = {}; list.forEach(function (x) { (groups[x.group || 'General'] = groups[x.group || 'General'] || []).push(x); });
        $('#slist').innerHTML = Object.keys(groups).map(function (g) {
          return '<h2 style="margin:18px 0 8px">' + esc(g) + '</h2>' + groups[g].map(function (x) {
            var id = 'setting:' + x.key, sm = ASR.summary(id), e = ASR.entry(id), st = ST[x.status];
            var prop = e.comments.filter(function (c) { return c.kind === 'change-request' && c.value != null && !c.resolved; }).slice(-1)[0];
            var rng = x.range ? 'Range ' + x.range[0] + '–' + x.range[1] + (x.unit ? ' ' + esc(x.unit) : '') : x.enum ? 'Options: ' + x.enum.map(esc).join(' · ') : (x.unit ? esc(x.unit) : '');
            var input = x.enum ? '<select data-sv="' + esc(x.key) + '" aria-label="Value to Propose">' + x.enum.map(function (o) { return '<option' + (o === x.value ? ' selected' : '') + '>' + esc(o) + '</option>'; }).join('') + '</select>'
              : x.type === 'boolean' ? '<select data-sv="' + esc(x.key) + '" aria-label="Value to Propose"><option' + (x.value ? ' selected' : '') + '>On</option><option' + (!x.value ? ' selected' : '') + '>Off</option></select>'
              : '<input data-sv="' + esc(x.key) + '" aria-label="Value to Propose" value="' + esc(fmt(x.value)) + '" style="width:160px">';
            var form = !w ? '<p class="small" style="margin:8px 0 0"><a href="' + shellLink('st-review') + '" target="_top">Sign in with your PIN</a> to approve or propose a value.</p>'
              : '<div class="row" style="margin-top:8px;gap:6px;flex-wrap:wrap">' + (x.status !== 'locked' ? '<button class="btn pri" data-sa="' + esc(x.key) + '">✓ Approve ' + esc(fmt(x.display != null ? x.display : x.value)) + '</button>' + input + '<button class="btn" data-sp="' + esc(x.key) + '">✎ Propose This Value</button>' : '') +
                '<button class="btn" data-sc="' + esc(x.key) + '">💬 Comment</button></div><textarea data-st="' + esc(x.key) + '" rows="2" placeholder="Why (optional for Approve)" style="width:100%;margin-top:6px"></textarea>';
            return '<div class="card" id="k-' + esc(x.key) + '" style="margin-bottom:10px"><div class="row sp" style="align-items:flex-start;gap:12px;flex-wrap:wrap"><div style="min-width:0;flex:1 1 260px"><h3 style="margin:0">' + esc(x.label) + ' ' + (x.decision_ref ? '<span class="st info">' + esc(x.decision_ref) + '</span>' : '') + (x.changed_in_2_3 ? ' <span class="st warn">↻ Changed in 2.3.0</span>' : '') + '</h3>' +
              '<p class="small muted" style="margin:2px 0 0"><code>' + esc(x.key) + '</code> · ' + esc(x.owner === 'pm' ? 'Hermes signs off (PM)' : 'CPO call; Jaden and Walt sign off') + ' · Editable by ' + esc(x.editable_by) + '</p></div>' +
              '<div style="text-align:right"><div style="font-size:20px;font-weight:700">' + esc(fmt(x.display != null ? x.display : x.value)) + (x.unit && typeof x.value === 'number' ? ' <span class="small muted">' + esc(x.unit) + '</span>' : '') + '</div><span class="st ' + stc(x.status) + '">' + st.icon + ' ' + st.word + '</span> <span class="st ' + CLS[sm.key] + '">' + sm.icon + ' ' + esc(sm.word) + '</span></div></div>' +
              '<p style="margin:8px 0 0">' + esc(x.rationale) + '</p><p class="small muted" style="margin:6px 0 0">Default ' + esc(fmt(x.default)) + (rng ? ' · ' + rng : '') + (x.earlier != null ? ' · In 2.2.0: ' + esc(fmt(x.earlier)) : '') + '</p>' +
              (x.citations.length ? '<p class="small muted" style="margin:4px 0 0">Sources: ' + x.citations.map(function (c) { return /^https?:/.test(c) ? '<a href="' + esc(c) + '" target="_blank" rel="noopener">' + esc(c.replace(/^https?:\/\//, '').split('/')[0]) + ' ↗</a>' : esc(c); }).join(' · ') + '</p>' : '') +
              (x.screens.length ? '<p class="small" style="margin:4px 0 0">Screens: ' + x.screens.map(function (sid) { return '<a href="' + shellLink(sid) + '" target="_top">' + esc(sid) + '</a>'; }).join(' · ') + '</p>' : '') +
              (prop ? '<p class="small" style="margin:6px 0 0"><span class="st warn">✎ Proposed Change</span> ' + esc(ASR.name(prop.by)) + ': <b>' + esc(fmt(prop.value)) + '</b> · ' + esc(prop.text) + '</p>' : '') +
              (e.comments.length ? '<details class="small" style="margin-top:6px"><summary>Notes (' + e.comments.length + ')</summary>' + e.comments.map(function (c) { return '<div style="border-top:1px solid var(--line);padding:4px 0"><b>' + esc(ASR.name(c.by)) + '</b> · ' + esc(c.kind) + (c.value != null ? ' · value <b>' + esc(fmt(c.value)) + '</b>' : '') + ' · ' + esc(c.text) + '</div>'; }).join('') + '</details>' : '') +
              (x.status === 'locked' ? '<p class="small muted" style="margin:8px 0 0">🔒 Product rule. Changing it is a product decision for Hermes; comment to raise it.</p>' : '') + form + '</div>';
          }).join('');
        }).join('') || '<p class="empty">Nothing matches.</p>';
        var g = ASR.gate(); $('#sgate').innerHTML = g.changes.length ? (g.ready ? '<span class="st ok">✓ All Doc Follow-Ups Done</span>' : '<span class="st warn">◆ ' + g.open + ' Doc Follow-Ups Open</span> <a href="' + shellLink('st-review') + '" target="_top">Close Them in the Review Hub</a>') : '';
      }
      function note(k) { var t = document.querySelector('[data-st="' + k + '"]'); return t ? t.value : ''; }
      document.addEventListener('click', function (ev) {
        var b;
        if ((b = ev.target.closest('[data-sa]'))) { var k = b.getAttribute('data-sa'); ASR.decide('setting:' + k, 'approved', note(k)); toast('Approved ' + k); }
        if ((b = ev.target.closest('[data-sp]'))) { var k2 = b.getAttribute('data-sp'), el = document.querySelector('[data-sv="' + k2 + '"]'), x = cfg.settings.filter(function (y) { return y.key === k2; })[0]; var v = el.value; if (x.type === 'number') v = +v; if (x.type === 'boolean') v = v === 'On'; ASR.proposeValue('setting:' + k2, v, note(k2)); toast('Proposed ' + fmt(v) + ' for ' + k2); }
        if ((b = ev.target.closest('[data-sc]'))) { var k3 = b.getAttribute('data-sc'), t = note(k3); if (!t.trim()) { document.querySelector('[data-st="' + k3 + '"]').focus(); return; } ASR.comment('setting:' + k3, 'comment', t); toast('Comment Saved'); }
        if (ev.target.closest('#sexp')) { var n = ASR.download(); toast('Saved ' + n); }
        if (ev.target.closest('#sjson')) {
          var out = JSON.parse(JSON.stringify(cfg)); out.settings.forEach(function (x) { var id = 'setting:' + x.key, sm = ASR.summary(id), e = ASR.entry(id); if (x.status !== 'locked' && sm.key === 'approved') { var p = e.comments.filter(function (c) { return c.kind === 'change-request' && c.value != null; }).slice(-1)[0]; if (p) x.value = p.value; x.status = 'approved'; } });
          var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(out, null, 1)], { type: 'application/json' })); a.download = 'settings.json'; a.click(); toast('settings.json With Approvals Applied');
        }
      });
      ['#sq', '#sf'].forEach(function (s) { $(s).addEventListener('input', draw); $(s).addEventListener('change', draw); });
      window.addEventListener('as:review', draw); window.addEventListener('storage', draw); draw();
      var k = (location.hash || '').replace('#', ''); if (k) { var t = document.getElementById(k); if (t) t.scrollIntoView(); }
    });
  }
  if (page === 'docs') {
    Promise.all([fetch(ROOT + 'config/docs-map.json').then(function (r) { return r.json(); }), fetch(ROOT + 'config/screens.json').then(function (r) { return r.json(); })]).then(function (r) {
      var dm = r[0], S = {}; r[1].screens.forEach(function (s) { S[s.id] = s; });
      function draw() {
        var k = $('#dk').value, q = ($('#dq').value || '').toLowerCase();
        var rows = Object.keys(dm.docs).filter(function (u) { var d = dm.docs[u]; return (!k || d.kind === k) && (!q || (d.title + ' ' + u + ' ' + d.screens.join(' ')).toLowerCase().indexOf(q) >= 0); });
        $('#dtab').innerHTML = '<table class="tbl"><thead><tr><th>Doc</th><th>Kind</th><th>Screens It Describes</th></tr></thead><tbody>' + rows.map(function (u) { var d = dm.docs[u], ext = /^https?:/.test(u);
          return '<tr><td><a href="' + esc(ext ? u : ROOT + u) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + esc(d.title) + (ext ? ' ↗' : '') + '</a></td><td class="small">' + esc(d.kind) + '</td><td class="small">' + (d.screens.length ? d.screens.map(function (sid) { return '<a href="' + shellLink(sid) + '" target="_top" title="' + esc(S[sid] ? S[sid].title : sid) + '">' + esc(sid) + '</a>'; }).join(' · ') : '<span class="st warn">◆ No Screen Yet</span>') + '</td></tr>'; }).join('') + '</tbody></table>';
        $('#dgaps').innerHTML = dm.gaps_no_doc.length ? dm.gaps_no_doc.map(function (sid) { return '<a href="' + shellLink(sid) + '" target="_top">' + esc(sid) + '</a>'; }).join(' · ') : 'None.';
        $('#dcount').textContent = rows.length + ' Docs · ' + Object.keys(dm.screens).length + ' Screens Mapped · ' + dm.gaps_no_doc.length + ' Screens With No Guide Yet';
      }
      var kinds = []; Object.keys(dm.docs).forEach(function (u) { if (kinds.indexOf(dm.docs[u].kind) < 0) kinds.push(dm.docs[u].kind); });
      $('#dk').innerHTML = '<option value="">All Kinds</option>' + kinds.map(function (x) { return '<option>' + esc(x) + '</option>'; }).join('');
      ['#dk', '#dq'].forEach(function (s) { $(s).addEventListener('input', draw); $(s).addEventListener('change', draw); }); draw();
    });
  }
})();
