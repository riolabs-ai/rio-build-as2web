"""UX/nav audit: links, dead ends, broken links, reachability, 390 overflow, tap targets, nav consistency. Usage: audit.py <folder> <out.json>"""
import json, sys, os, subprocess, time, re
from urllib.parse import urlparse, urljoin
from playwright.sync_api import sync_playwright
DIR, OUTF = sys.argv[1], sys.argv[2]
port = sys.argv[3] if len(sys.argv) > 3 else '4398'
srv = subprocess.Popen(['python3', '-m', 'http.server', port, '--bind', '127.0.0.1'], cwd=DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1); BASE = f'http://127.0.0.1:{port}/'
S = json.load(open(DIR + '/config/screens.json'))['screens']
JS = r"""() => {
 const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
 const out = { links: [], small: 0, h1: document.querySelectorAll('h1').length, overflow: document.documentElement.scrollWidth - innerWidth,
   navs: Array.from(document.querySelectorAll('nav[aria-label]')).map(n => n.getAttribute('aria-label')), help: !!document.querySelector('[data-help], a[href*="help"]'), badge: (document.querySelector('#as-review-badge code')||{}).textContent || null };
 for (const a of document.querySelectorAll('a[href]')) { if (a.closest('#as-review-badge')) continue; out.links.push({ h: a.getAttribute('href'), abs: a.href, v: vis(a), t: (a.innerText||a.getAttribute('aria-label')||'').trim().slice(0,40) }); }
 for (const e of document.querySelectorAll('a[href],button,input,select,[role=tab]')) { if (!vis(e) || e.closest('#as-review-badge')) continue; const r = e.getBoundingClientRect(); if ((r.height < 32 || r.width < 24) && !(e.tagName==='A' && getComputedStyle(e).display==='inline')) out.small++; }
 out.buttons = document.querySelectorAll('button').length;
 return out; }"""
res = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for vp in (1280, 390):
        ctx = b.new_context(viewport={'width': vp, 'height': 860 if vp == 1280 else 844})
        for s in S:
            pg = ctx.new_page(); bad = []
            pg.on('response', lambda r: bad.append(f'{r.status} {r.url}') if r.status >= 400 else None)
            try: pg.goto(BASE + s['path'], wait_until='networkidle', timeout=30000); pg.wait_for_timeout(150)
            except Exception as e: bad.append('goto ' + str(e)[:80])
            r = pg.evaluate(JS); r['bad'] = bad; r['vp'] = vp
            res.setdefault(s['id'], {})[vp] = r; pg.close()
        ctx.close()
    b.close()
srv.terminate()
# static analysis on 1280 links
paths = {}
for s in S: paths.setdefault(s['path'].split('?')[0].split('#')[0], []).append(s['id'])
rep = {'screens': {}, 'broken': [], 'deadends': [], 'external': {}, 'hash_only': {}}
graph = {}
for s in S:
    r = res[s['id']][1280]; r3 = res[s['id']][390]
    internal = set(); ext = set(); broken = []; hashonly = 0
    for l in r['links']:
        h = l['h']
        if h.startswith('#') or h.startswith('javascript'): hashonly += 1; continue
        if h.startswith('mailto:') or h.startswith('tel:'): continue
        u = urlparse(l['abs'])
        if u.netloc != f'127.0.0.1:{port}': ext.add(u.netloc); continue
        rel = u.path[1:] or 'index.html'
        if rel.endswith('/'): rel += 'index.html'
        if not os.path.exists(os.path.join(DIR, rel)): broken.append(h); continue
        if rel in paths: internal.update(paths[rel])
        elif rel.endswith('.html'): internal.add('unreg:' + rel)
    graph[s['id']] = sorted(x for x in internal if not x.startswith('unreg:'))
    vis_links = sum(1 for l in r['links'] if l['v'])
    row = dict(id=s['id'], group=s.get('group'), ver=s.get('ver', '2.0.0'), links=len(r['links']), visible_links=vis_links, internal_targets=len(internal), external=sorted(ext), broken=broken,
               hash_only=hashonly, overflow390=r3['overflow'], small390=r3['small'], h1=r['h1'], navs=r['navs'], badge=r['badge'], badge390=r3['badge'], bad=r['bad'][:5])
    rep['screens'][s['id']] = row
    if broken: rep['broken'].append((s['id'], broken))
    if not internal: rep['deadends'].append(s['id'])
# reachability from shell entry points (public home, sign-in, dashboard) by clicking only
from collections import deque
def reach(starts):
    seen = set(starts); q = deque(starts)
    while q:
        x = q.popleft()
        for y in graph.get(x, []):
            if y not in seen: seen.add(y); q.append(y)
    return seen
R = reach(['pub-home'])
rep['unreachable_from_home'] = [s['id'] for s in S if s['id'] not in R]
rep['inbound'] = {s['id']: sum(1 for k, v in graph.items() if s['id'] in v and k != s['id']) for s in S}
json.dump(rep, open(OUTF, 'w'), indent=1)
print('screens', len(S), 'broken', len(rep['broken']), 'deadends', len(rep['deadends']), 'unreachable', len(rep['unreachable_from_home']), 'overflow390', sum(1 for r in rep['screens'].values() if r['overflow390'] > 0))
