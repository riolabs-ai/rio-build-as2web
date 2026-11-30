/* Template Builder: renders the form from window.AS_TPL_SCHEMA (schema/relationship-template.schema.json),
   live preview, best-practice check, aspect type-ahead, autosaved draft and saved defaults. Vanilla JS. */
(function () {
  var S = window.AS_TPL_SCHEMA, PRE = window.AS_TPL_PRESETS, LEX = window.AS_TPL_LEX, AS = window.AS = window.AS || {};
  var root = document.getElementById('tb'); if (!root) return;
  var DKEY = 'as.builder.draft.v1', PKEY = 'as.prefs.v1';
  function ls(k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var prefs = ls(PKEY, {});
  function dflt(v) { if (typeof v !== 'string') return v; var m = /^\{\{user\.(\w+)\}\}$/.exec(v); if (!m) return v; var k = 'user.' + m[1]; return prefs[k] != null ? prefs[k] : ({ 'user.default_mode': 'basic', 'user.default_tolerance': 'standard', 'user.default_reminders': 'standard', 'user.my_label': '' })[k]; }
  var preset = root.getAttribute('data-preset') || 'blank';
  var draft = root.hasAttribute('data-use-draft') ? ls(DKEY, null) : null;
  var M = JSON.parse(JSON.stringify(draft || PRE[preset] || PRE.blank));
  Object.keys(S.properties).forEach(function (k) { if ((M[k] === '' || M[k] == null) && S.properties[k]['default'] !== undefined) M[k] = dflt(S.properties[k]['default']); });
  var INP = 'flex h-11 w-full rounded-md border border-input bg-background px-3 text-sm placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring lg:h-10';
  function help(id, txt) { return txt ? '<button type="button" class="ml-1 inline-flex size-5 items-center justify-center rounded-full border text-[11px] font-semibold text-deep hover:bg-mist" aria-expanded="false" aria-controls="' + id + '-help" data-reveal="' + id + '-help" aria-label="Help">?</button><p id="' + id + '-help" class="mt-1 rounded-md bg-status p-2 text-xs" hidden>' + esc(txt) + '</p>' : ''; }
  function fieldHtml(k) {
    var p = S.properties[k], u = p['x-ui'] || {}, id = 'tb-' + k, v = M[k];
    var lab = '<div><label for="' + id + '" class="text-sm font-medium text-foreground">' + esc(u.label) + (S.required.indexOf(k) >= 0 ? '' : ' <span class="font-normal text-muted-foreground">(Optional)</span>') + '</label>' + help(id, u.help) + '</div>';
    if (u.widget === 'textarea') return '<div class="space-y-1.5">' + lab + '<textarea id="' + id + '" data-k="' + k + '" rows="2" maxlength="' + (p.maxLength || 200) + '" class="w-full rounded-md border border-input bg-background p-3 text-sm" placeholder="' + esc(u.placeholder) + '">' + esc(v) + '</textarea><p class="text-right text-xs text-muted-foreground" data-count="' + k + '">' + (v || '').length + ' / ' + p.maxLength + '</p></div>';
    if (u.widget === 'segmented') return '<fieldset class="space-y-1.5"><legend class="text-sm font-medium">' + esc(u.label) + '</legend><div class="flex flex-wrap gap-1.5">' + p['enum'].map(function (e) { return '<label class="cursor-pointer rounded-full border px-3 py-1.5 text-sm has-[:checked]:border-action has-[:checked]:bg-action has-[:checked]:text-action-foreground"><input type="radio" class="sr-only" name="' + id + '" value="' + e + '" data-k="' + k + '"' + (v === e ? ' checked' : '') + '>' + esc(u.enumLabels[e]) + '</label>'; }).join('') + '</div></fieldset>';
    if (u.widget === 'radio') return '<fieldset class="space-y-1.5"><legend class="text-sm font-medium">' + esc(u.label) + '</legend><div class="grid gap-2 sm:grid-cols-' + Math.min(3, p['enum'].length) + '">' + p['enum'].map(function (e) { return '<label class="flex cursor-pointer items-start gap-2 rounded-md border bg-background p-3 has-[:checked]:border-action has-[:checked]:bg-status"><input type="radio" name="' + id + '" value="' + e + '" data-k="' + k + '" class="mt-0.5 size-4 accent-[hsl(var(--action))]"' + (v === e ? ' checked' : '') + '><span><span class="block font-medium text-primary">' + esc(u.enumLabels[e]) + '</span><span class="block text-xs text-muted-foreground">' + esc((u.enumHints || {})[e] || '') + '</span></span></label>'; }).join('') + '</div></fieldset>';
    if (u.widget === 'select') return '<div class="space-y-1.5">' + lab + '<select id="' + id + '" data-k="' + k + '" class="' + INP + '">' + p['enum'].map(function (e) { return '<option value="' + e + '"' + (v === e ? ' selected' : '') + '>' + esc(u.enumLabels[e]) + '</option>'; }).join('') + '</select></div>';
    if (u.widget === 'pattern') return '<div class="space-y-1.5">' + lab + '<select id="' + id + '" data-k="' + k + '" class="' + INP + '">' + LEX['lexicon.name_patterns'].map(function (o) { return '<option value="' + esc(o.label) + '"' + (v === o.label ? ' selected' : '') + '>' + esc(o.hint) + '</option>'; }).join('') + '</select><p class="text-xs text-muted-foreground">Preview: <strong data-pattern-preview></strong></p></div>';
    var sug = u.suggest ? ' data-suggest="' + u.suggest + '" autocomplete="off"' : '';
    return '<div class="space-y-1.5">' + lab + '<input id="' + id + '" data-k="' + k + '" value="' + esc(v) + '" maxlength="' + (p.maxLength || 80) + '" placeholder="' + esc(u.placeholder) + '" class="' + INP + '"' + sug + '></div>';
  }
  function aspectRow(a, i) {
    return '<li class="rounded-md border bg-background p-3" data-i="' + i + '"><div class="flex items-center gap-2"><span class="font-mono text-xs text-muted-foreground">' + ('0' + (i + 1)).slice(-2) + '</span>' +
      '<input aria-label="Aspect ' + (i + 1) + ' Name" data-a="title" value="' + esc(a.title) + '" placeholder="e.g. Showing Up" class="' + INP + ' font-medium">' +
      '<input type="checkbox" role="switch" aria-label="Include Aspect ' + (i + 1) + '" data-a="enabled"' + (a.enabled !== false ? ' checked' : '') + ' class="size-5 shrink-0 accent-[hsl(var(--action))]">' +
      '<button type="button" class="inline-flex size-9 shrink-0 items-center justify-center rounded-md text-primary hover:bg-mist" data-del="' + i + '" aria-label="Remove Aspect ' + (i + 1) + '">✕</button></div>' +
      '<div class="mt-2 space-y-2"><input aria-label="Question" data-a="question" value="' + esc(a.question) + '" placeholder="How reliably does the other show up?" class="' + INP + '">' +
      '<div class="grid grid-cols-2 gap-2"><input aria-label="1 Means" data-a="low" value="' + esc(a.low) + '" placeholder="1 · Rarely" class="' + INP + '"><input aria-label="5 Means" data-a="high" value="' + esc(a.high) + '" placeholder="5 · Always" class="' + INP + '"></div></div></li>';
  }
  function render() {
    var html = '';
    S['x-sections'].forEach(function (sec) {
      html += '<section class="rounded-lg border bg-card p-4 shadow-sm lg:p-5" aria-labelledby="sec-' + sec.id + '"><h2 id="sec-' + sec.id + '" class="mb-3 text-base font-semibold text-primary">' + esc(sec.title) + '</h2><div class="space-y-4">';
      sec.fields.forEach(function (k) {
        if (k === 'aspects') {
          var u = S.properties.aspects['x-ui'];
          html += '<p class="text-sm text-muted-foreground">' + esc(u.help) + '</p><ul class="space-y-2" id="tb-aspects">' + M.aspects.map(aspectRow).join('') + '</ul>' +
            '<div class="rounded-md border border-dashed p-3"><label for="tb-add" class="text-sm font-medium">Add an Aspect</label><div class="mt-1.5 flex gap-2"><div class="relative flex-1"><input id="tb-add" autocomplete="off" placeholder="Type to search, e.g. Money" class="' + INP + '" role="combobox" aria-expanded="false" aria-controls="tb-add-list"><ul id="tb-add-list" role="listbox" class="absolute left-0 right-0 top-full z-30 mt-1 max-h-60 overflow-auto rounded-md border bg-background p-1 text-sm shadow-md" hidden></ul></div>' +
            '<button type="button" id="tb-add-btn" class="inline-flex h-11 items-center rounded-md border border-input bg-background px-3 text-sm font-medium hover:bg-mist lg:h-10">Add Blank</button></div><p class="mt-1 text-xs text-muted-foreground">Picking a library Aspect fills its question and both scale ends.</p></div>';
        } else html += fieldHtml(k);
      });
      html += '</div></section>';
    });
    root.innerHTML = html; preview(); bindAdd(); if (AS.bindSuggest && document.documentElement.hasAttribute('data-tokens')) AS.bindSuggest();
  }
  function enabled() { return M.aspects.filter(function (a) { return a.enabled !== false && a.title; }); }
  function checks() {
    var en = enabled(), blame = LEX['lexicon.blame_words'], rec = S.properties.aspects['x-recommended'];
    var R = [];
    R.push(['count', en.length >= rec[0] && en.length <= rec[1] ? 'pass' : (en.length < 3 ? 'fix' : 'tip'), en.length + ' Aspects on. ' + rec[0] + ' to ' + rec[1] + ' work best.']);
    var noQ = en.filter(function (a) { return !/\?\s*$/.test(a.question || ''); });
    R.push(['question', noQ.length ? 'tip' : 'pass', noQ.length ? noQ.map(function (a) { return a.title; }).join(', ') + ': end the question with “?”' : 'Every question asks, not tells.']);
    var bl = en.filter(function (a) { var q = (a.question || '').toLowerCase(); return blame.some(function (w) { return new RegExp('\\b' + w + '\\b').test(q); }); });
    R.push(['neutral', bl.length ? 'tip' : 'pass', bl.length ? bl.map(function (a) { return a.title; }).join(', ') + ': reads as blame. Try “how often” instead of “always” or “never”.' : 'No blame words.']);
    var same = en.filter(function (a) { return !a.low || !a.high || a.low.toLowerCase() === a.high.toLowerCase(); });
    R.push(['ends', same.length ? 'fix' : 'pass', same.length ? same.map(function (a) { return a.title; }).join(', ') + ': give 1 and 5 different words.' : 'Each scale end is a different idea.']);
    R.push(['labels', M.initiator_label && M.counterparty_label ? 'pass' : 'fix', M.initiator_label && M.counterparty_label ? 'Both people have a label.' : 'Add a label for both people.']);
    R.push(['name', (M.name || '').length >= 3 ? 'pass' : 'fix', (M.name || '').length >= 3 ? 'Name looks good.' : 'Give the template a name.']);
    return R;
  }
  var CH = { pass: ['Pass', 'bg-synch-tint text-synch border-synch/30', '✓'], tip: ['Tip', 'bg-small-gap-tint text-small-gap border-small-gap/30', '◐'], fix: ['To Fix', 'bg-gap-tint text-gap border-gap/30', '◆'] };
  function chip(s) { var c = CH[s]; return '<span class="inline-flex shrink-0 items-center gap-1 rounded-full border px-2 py-0.5 text-xs font-semibold ' + c[1] + '"><span aria-hidden="true">' + c[2] + '</span>' + c[0] + '</span>'; }
  function preview() {
    var en = enabled(), cat = S.properties.category['x-ui'].enumLabels[M.category] || '';
    var mins = Math.max(1, Math.round(en.length * (M.mode === 'advanced' ? 1.2 : 0.6)));
    var pv = document.getElementById('tb-preview');
    if (pv) pv.innerHTML = '<div class="rounded-md border bg-background p-4"><p class="text-base font-semibold text-primary">' + esc(M.name || 'Untitled Template') + '</p><p class="mt-1 text-sm">' + esc(M.summary || 'Add a one-line summary so people know who it’s for.') + '</p>' +
      '<div class="mt-2 flex flex-wrap gap-1.5 text-xs"><span class="rounded-full border px-2 py-0.5">' + esc(cat) + '</span><span class="rounded-full border px-2 py-0.5">' + en.length + ' Aspects</span><span class="rounded-full border px-2 py-0.5">About ' + mins + ' Minutes</span><span class="rounded-full border px-2 py-0.5">' + esc(M.initiator_label || '…') + ' and ' + esc(M.counterparty_label || '…') + '</span></div></div>' +
      (en[0] ? '<div class="mt-3 rounded-md border bg-background p-4"><p class="text-xs text-muted-foreground">What They Answer · Aspect 1 of ' + en.length + '</p><p class="font-medium text-primary">' + esc(en[0].title) + '</p><p class="text-sm">' + esc(en[0].question) + '</p><div class="mt-2 grid grid-cols-5 gap-1" aria-hidden="true">' + [1, 2, 3, 4, 5].map(function (n) { return '<span class="rounded bg-scale-' + n + ' py-1 text-center text-xs font-semibold">' + n + '</span>'; }).join('') + '</div><p class="mt-1 flex justify-between text-xs text-muted-foreground"><span>1 · ' + esc(en[0].low) + '</span><span>5 · ' + esc(en[0].high) + '</span></p></div>' : '');
    var ck = document.getElementById('tb-checks');
    if (ck) { var R = checks(); ck.innerHTML = R.map(function (r) { return '<li class="flex items-start gap-2">' + chip(r[1]) + '<span>' + esc(r[2]) + '</span></li>'; }).join(''); var ok = R.filter(function (r) { return r[1] === 'pass'; }).length; document.getElementById('tb-score').textContent = ok + ' of ' + R.length + ' Pass'; }
    var pp = document.querySelector('[data-pattern-preview]'); if (pp) pp.textContent = AS.resolve ? AS.resolve(M.name_pattern) : M.name_pattern;
    var cnt = document.querySelector('[data-count="summary"]'); if (cnt) cnt.textContent = (M.summary || '').length + ' / 140';
    save(DKEY, M); var st = document.getElementById('tb-saved'); if (st) st.textContent = 'Draft Saved';
  }
  root.addEventListener('input', function (e) {
    var el = e.target, k = el.getAttribute('data-k'), a = el.getAttribute('data-a');
    if (k) M[k] = el.value;
    if (a) { var i = +el.closest('[data-i]').getAttribute('data-i'); M.aspects[i][a] = el.type === 'checkbox' ? el.checked : el.value; }
    preview();
  });
  root.addEventListener('change', function (e) { var el = e.target; if (el.getAttribute('data-k')) { M[el.getAttribute('data-k')] = el.value; preview(); } if (el.getAttribute('data-a') === 'enabled') { var i = +el.closest('[data-i]').getAttribute('data-i'); M.aspects[i].enabled = el.checked; preview(); } });
  root.addEventListener('click', function (e) { var d = e.target.closest('[data-del]'); if (d) { M.aspects.splice(+d.getAttribute('data-del'), 1); render(); } });
  function bindAdd() {
    var inp = document.getElementById('tb-add'), box = document.getElementById('tb-add-list'), idx = -1, items = [];
    function draw() {
      var q = inp.value.trim().toLowerCase(), have = M.aspects.map(function (a) { return a.title.toLowerCase(); });
      items = LEX['lexicon.aspects'].filter(function (x) { return have.indexOf(x.label.toLowerCase()) < 0 && (!q || (x.label + ' ' + x.hint + ' ' + x.question).toLowerCase().indexOf(q) >= 0); }).slice(0, 8);
      box.innerHTML = items.map(function (x, i) { return '<li role="option" id="tb-opt-' + i + '" aria-selected="' + (i === idx) + '" class="cursor-pointer rounded-sm px-2 py-2 ' + (i === idx ? 'bg-mist' : 'hover:bg-mist') + '"><span class="flex justify-between gap-2"><span class="font-medium">' + esc(x.label) + '</span><span class="text-xs text-muted-foreground">' + esc(x.hint) + '</span></span><span class="block text-xs text-muted-foreground">' + esc(x.question) + '</span></li>'; }).join('');
      box.hidden = !items.length || document.activeElement !== inp; inp.setAttribute('aria-expanded', !box.hidden);
    }
    function pick(i) { var x = items[i]; if (!x) return; M.aspects.push({ title: x.label, question: x.question, low: x.low, high: x.high, enabled: true }); render(); if (AS.toast) AS.toast(x.label + ' Added'); document.getElementById('tb-add').focus(); }
    inp.addEventListener('focus', function () { idx = -1; draw(); });
    inp.addEventListener('input', function () { idx = -1; draw(); });
    inp.addEventListener('blur', function () { setTimeout(function () { box.hidden = true; }, 150); });
    inp.addEventListener('keydown', function (e) { if (e.key === 'ArrowDown') { e.preventDefault(); idx = Math.min(items.length - 1, idx + 1); draw(); } else if (e.key === 'ArrowUp') { e.preventDefault(); idx = Math.max(0, idx - 1); draw(); } else if (e.key === 'Enter') { e.preventDefault(); if (idx >= 0) pick(idx); else if (inp.value.trim()) { M.aspects.push({ title: inp.value.trim(), question: '', low: '', high: '', enabled: true }); render(); } } });
    box.addEventListener('mousedown', function (e) { var li = e.target.closest('li'); if (li) { e.preventDefault(); pick(+li.id.split('-').pop()); } });
    document.getElementById('tb-add-btn').addEventListener('click', function () { M.aspects.push({ title: '', question: '', low: '', high: '', enabled: true }); render(); });
  }
  document.addEventListener('click', function (e) {
    if (e.target.closest('#tb-remember')) { var p = ls(PKEY, {}); p['user.default_mode'] = M.mode; p['user.default_tolerance'] = M.tolerance; p['user.default_reminders'] = M.reminders; if (M.initiator_label) p['user.my_label'] = M.initiator_label; save(PKEY, p); AS.toast && AS.toast('Saved as Your Defaults'); }
    if (e.target.closest('#tb-export')) { var b = new Blob([JSON.stringify(M, null, 1)], { type: 'application/json' }); var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = (M.name || 'template').toLowerCase().replace(/[^a-z0-9]+/g, '-') + '.template.json'; a.click(); }
    if (e.target.closest('#tb-reset')) { localStorage.removeItem(DKEY); M = JSON.parse(JSON.stringify(PRE[preset] || PRE.blank)); render(); }
    var sp = e.target.closest('[data-start]'); if (sp) { M = JSON.parse(JSON.stringify(PRE[sp.getAttribute('data-start')])); Object.keys(S.properties).forEach(function (k) { if ((M[k] === '' || M[k] == null) && S.properties[k]['default'] !== undefined) M[k] = dflt(S.properties[k]['default']); }); render(); }
  });
  render();
  document.addEventListener('as:tokens', preview);
})();
