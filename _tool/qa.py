import json, re, sys, os, subprocess, time, colorsys
from playwright.sync_api import sync_playwright
OUT = '/workspace/alignsynch/work/unified/out/spec-prototype-v2-unified'
sys.path.insert(0, os.path.dirname(__file__)); from screens import SCREENS
srv = subprocess.Popen(['python3', '-m', 'http.server', '4399', '--bind', '127.0.0.1'], cwd=OUT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
BASE = 'http://127.0.0.1:4399/'
KEY = set(sys.argv[1].split(',')) if len(sys.argv) > 1 and sys.argv[1] != 'none' else set()
if 'ALL22' in KEY: KEY |= {s['id'] for s in SCREENS if s.get('ver') == '2.2.0'}
if 'ALL' in KEY: KEY |= {s['id'] for s in SCREENS}
SHOTS = OUT + '/shots'; os.makedirs(SHOTS, exist_ok=True)
JS = r"""() => {
 const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
 const badge = document.querySelector('#as-review-badge code');
 const out = { overflow: document.documentElement.scrollWidth - innerWidth, badge: badge ? badge.textContent : null, red: [], tc: [], text: '' };
 const minor = new Set(['a','an','the','and','or','but','for','nor','of','on','in','to','at','by','up','as','is','it','vs','via','with','from','into','per','your','you','if','than','so','no','not','be','are','was','this','that','its','our','my','me','we','they','them','i','what','when','do','does','can','get','will','has','have']);
 for (const e of document.querySelectorAll('body *')) {
   if (!vis(e) || e.closest('#as-review-badge')) continue;
   const cs = getComputedStyle(e);
   for (const p of ['color', 'backgroundColor', 'borderTopColor']) {
     const m = /rgba?\((\d+), (\d+), (\d+)(?:, ([\d.]+))?\)/.exec(cs[p]); if (!m) continue;
     if (m[4] !== undefined && +m[4] < 0.3) continue;
     if (p === 'borderTopColor' && parseFloat(cs.borderTopWidth) === 0) continue;
     const [r, g, b] = [m[1] / 255, m[2] / 255, m[3] / 255]; const mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn;
     if (d < 0.0001) continue; const s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn);
     let h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h = (h * 60 + 360) % 360;
     if ((h < 8 || h > 340) && s > 0.45 && l > 0.25 && l < 0.75) out.red.push(e.tagName + '.' + (e.className && e.className.baseVal === undefined ? String(e.className).slice(0, 60) : '') + ' ' + p + ' ' + cs[p]);
   }
   if (e.matches('h1,h2,h3,h4,button,[role=tab],th,label,[data-qh*="badge"]') && e.children.length < 4) {
     const t = (e.innerText || '').trim().replace(/\s+/g, ' ');
     if (!t || t.length > 60 || /[.?!:]$/.test(t) && t.split(' ').length > 5) continue;
     const w = t.split(' ').filter(x => /^[a-z]/.test(x) && !minor.has(x.replace(/[^a-z]/g, '')) && x.length > 2);
     if (w.length && t.split(' ').length >= 2) out.tc.push(t);
   }
 }
 out.text = document.body.innerText;
 return out;
}"""
res = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for vp in (1280, 390):
        ctx = b.new_context(viewport={'width': vp, 'height': 860 if vp == 1280 else 844}, device_scale_factor=1)
        for s in SCREENS:
            pg = ctx.new_page(); errs = []; bad = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('response', lambda r: bad.append(f'{r.status} {r.url}') if r.status >= 400 else None)
            pg.on('requestfailed', lambda r: bad.append(f'FAIL {r.url}') if '127.0.0.1' in r.url else None)
            try:
                pg.goto(BASE + s['path'], wait_until='networkidle', timeout=30000)
            except Exception as e:
                errs.append('goto ' + str(e)[:100])
            pg.wait_for_timeout(250)
            r = pg.evaluate(JS)
            t = r.pop('text')
            leak = []
            if s.get('role') == 'counterparty':
                for pat in [r'\$\s?\d', r'\b[Tt]rial\b', r'\b[Cc]ard\b', r'\b[Pp]rice\b', r'\b[Bb]illing\b', r'\bper month\b', r'\bExtra Week\b', r'\bSubscription\b']:
                    for m in re.finditer(pat, t):
                        leak.append(t[max(0, m.start() - 50):m.end() + 50].replace('\n', ' '))
            row = dict(id=s['id'], vp=vp, overflow=r['overflow'], badge=r['badge'], red=r['red'][:5], tc=sorted(set(r['tc']))[:40], errs=errs[:5], bad=sorted(set(bad))[:8], leak=leak[:12])
            res.append(row)
            if s['id'] in KEY:
                pg.close(); c2 = b.new_context(viewport={'width': vp, 'height': 860 if vp == 1280 else 844}); pg = c2.new_page()
                pg.goto(BASE + s['path'], wait_until='networkidle'); pg.wait_for_timeout(300)
                h = pg.evaluate('document.documentElement.scrollHeight')
                pg.set_viewport_size({'width': vp, 'height': min(h, 1800 if vp == 1280 else 2400)})
                pg.wait_for_timeout(150)
                pg.screenshot(path=f"{SHOTS}/{s['id']}-{vp}.png")
                c2.close(); continue
            pg.close()
        ctx.close()
    # shell screenshots
    for vp, w in ((1280, 1440), (390, 1440)):
        ctx = b.new_context(viewport={'width': w, 'height': 900})
        pg = ctx.new_page(); pg.goto(BASE + f'index.html#/rd-invited?vp={vp}', wait_until='networkidle'); pg.wait_for_timeout(600)
        pg.screenshot(path=f'{SHOTS}/_shell-rd-invited-vp{vp}.png'); ctx.close()
    # v2.2 shell states: review panel (signed out, PIN never typed), version 2.0.0, RioLabs placeholder, phone-width shell
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}); pg = ctx.new_page()
    pg.goto(BASE + 'index.html#/bill-trial?vp=1280', wait_until='networkidle'); pg.evaluate("localStorage.setItem('as.rv.open','1')"); pg.reload(wait_until='networkidle'); pg.wait_for_timeout(800)
    pg.screenshot(path=f'{SHOTS}/_shell-review-panel.png')
    pg.select_option('#ws-ver', '2.0.0'); pg.wait_for_timeout(700); pg.screenshot(path=f'{SHOTS}/_shell-version-2.0.0.png')
    pg.select_option('#ws-ver', '2.2.0'); pg.select_option('#ws-org', 'riolabs'); pg.wait_for_timeout(700); pg.screenshot(path=f'{SHOTS}/_shell-riolabs-empty.png')
    pg.select_option('#ws-org', 'alignsynch'); pg.wait_for_timeout(300); ctx.close()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}); pg = ctx.new_page()
    pg.goto(BASE + 'index.html#/dash-i?vp=390', wait_until='networkidle'); pg.wait_for_timeout(700); pg.screenshot(path=f'{SHOTS}/_shell-phone-390.png'); ctx.close()
    # v2.3 shell states: grouped journey nav with docs strip, settings dashboard, docs index
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}); pg = ctx.new_page()
    for sid, name in (('dash-c', 'nav-docs-strip'), ('st-settings-system', 'settings-system'), ('st-docs', 'docs-index'), ('st-review', 'review-hub')):
        pg.goto(BASE + f'index.html#/{sid}?vp=1280', wait_until='networkidle'); pg.wait_for_timeout(900); pg.screenshot(path=f'{SHOTS}/_shell-2.3-{name}.png')
    ctx.close()
    b.close()
srv.terminate()
json.dump(res, open('/workspace/alignsynch/work/unified/qa.json', 'w'), indent=1, ensure_ascii=False)
print('rows', len(res))
