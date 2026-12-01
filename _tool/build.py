#!/usr/bin/env python3
"""Build spec-prototype-v2-unified from canonical project-spec sources. No build step needed to view the output."""
import os, re, shutil, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from screens import SCREENS, G, SECTIONS
ROOT = '/workspace/alignsynch/work/unified'
SRC = ROOT + '/src/project-spec'
OUT = ROOT + '/out/spec-prototype-v2-unified'
P = SRC + '/spec-design-v2-prototype'
RC = SRC + '/spec-design-v2-rc1.3-bundle/01-answer-screen-paused-1223'
B09 = SRC + '/spec-design-v2-bundles/09-spec-design-system-tokens-v2'
B13 = SRC + '/spec-design-v2-bundles/13-admin-project-spec'
W = SRC + '/spec-website-v2'
FIXES = []   # (file, rule, before, after)

def fix(text, file, rule, before, after, count=None, regex=False):
    n = len(re.findall(before, text)) if regex else text.count(before)
    if n == 0:
        raise SystemExit(f'PATCH MISSED: {file} :: {rule} :: {before[:80]!r}')
    if count is not None and n != count:
        raise SystemExit(f'PATCH COUNT {n}!={count}: {file} :: {rule}')
    FIXES.append((file, rule, before if not regex else 're:' + before, after if isinstance(after, str) else ('Home · Features · Pricing · About · Blog · Support · Docs (+ Sign In in the mobile menu)' if 'public nav' in rule else 'Home · My Relationships · Templates · Chat · Payment, then Settings · Help in the sidebar foot'), n))
    return re.sub(before, after, text) if regex else text.replace(before, after)

def inject(text, depth):
    up = '../' * depth
    tag = f'<script src="{up}assets/screens.js"></script><script src="{up}assets/review.js"></script>'
    return text.replace('</body>', tag + '\n</body>', 1) if '</body>' in text else text + tag

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + '/app/assets'); os.makedirs(OUT + '/assets')

# ---------- app/ : canonical prototype pages ----------
for a in ['tokens.css', 'tw-config.js', 'proto.js', 'crud-matrix.js']:
    shutil.copy(f'{P}/assets/{a}', f'{OUT}/app/assets/{a}')
shutil.copy(f'{RC}/js/tailwind-3.4.17.js', f'{OUT}/app/assets/tailwind-3.4.17.js')
shutil.copy(f'{RC}/css/inter.css', f'{OUT}/app/assets/inter.css')
shutil.copytree(f'{RC}/fonts', f'{OUT}/app/fonts')
for img in ['alignsynch-icon.png', 'alignsynch-logo.png']:
    shutil.copy(f'{P}/{img}', f'{OUT}/app/{img}')


# ---------- CPO decision 2026-11-29: public nav = website v2 menu; header CTA "Start Free" ----------
DOCS = 'https://alignsynch-v2-docs-preview.vercel.app/'
SITE_NAV = [('Home', '../site/01-home/index.html'), ('Features', '../site/02-features/wireframe.html'), ('Pricing', 'pricing.html'),
            ('About', '../site/04-about/wireframe.html'), ('Blog', '../site/06-blog/wireframe.html'), ('Support', '../site/05-contact-support/wireframe.html'), ('Docs', DOCS)]
NAV_RULE = 'CPO decision 2026-11-29: public nav = website v2 menu (Home · Features · Pricing · About · Blog · Support · Docs)'
def public_nav(t, rel, current):
    d_cls = 'rounded-md px-3 py-2 text-sm font-medium transition-colors hover:bg-mist text-foreground'
    d_cur = 'rounded-md px-3 py-2 text-sm font-medium transition-colors hover:bg-mist text-primary underline decoration-accent decoration-2 underline-offset-8'
    m_cls = 'flex h-11 items-center rounded-md px-3 text-base font-medium text-foreground hover:bg-mist'
    def ext(h): return ' target="_blank" rel="noopener"' if h.startswith('http') else ''
    desk = ''.join(f'<a href="{h}" class="{d_cur if n == current else d_cls}"{" aria-current=page" if n == current else ""}{ext(h)}>{n}{" ↗" if h.startswith("http") else ""}</a>' for n, h in SITE_NAV)
    mob = ''.join(f'<a href="{h}" class="{m_cls}"{ext(h)}>{n}{" ↗" if h.startswith("http") else ""}</a>' for n, h in SITE_NAV) + f'<a href="start.html" class="{m_cls}">Sign In</a>'
    t = fix(t, rel, NAV_RULE, r'(<nav class="ml-6 hidden items-center gap-1 md:flex" aria-label="Main">).*?(</nav>)', lambda m: m.group(1) + desk + m.group(2), count=1, regex=True)
    t = fix(t, rel, NAV_RULE + ' (mobile menu)', r'(<nav id="pub-menu"[^>]*>).*?(</nav>)', lambda m: m.group(1) + mob + m.group(2), count=1, regex=True)
    t = fix(t, rel, NAV_RULE + ' (logo goes to Home)', '<a href="relationship-templates.html" class="flex items-center gap-2" aria-label="AlignSynch home">', '<a href="../site/01-home/index.html" class="flex items-center gap-2" aria-label="AlignSynch home">')
    return t

PUBLIC = {'pricing.html', 'relationship-templates.html', 'relationship-template-public.html'}
pages = sorted(f for f in os.listdir(P) if f.endswith('.html'))
for f in pages:
    t = open(f'{P}/{f}', encoding='utf-8').read()
    name = 'flow-map.html' if f == 'index.html' else f
    rel = f'app/{name}'
    # offline assets (same files the rc1.3 bundle vendored)
    t = t.replace('<script src="https://cdn.tailwindcss.com/3.4.17"></script>', '<script src="assets/tailwind-3.4.17.js"></script>')
    t = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*', '', t)
    t = re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Inter[^"]*" rel="stylesheet">', '<link rel="stylesheet" href="assets/inter.css">', t)
    # home link: public pages -> website home, app pages -> Start, flow map stays a reference page
    if f != 'index.html':
        home = '../site/01-home/index.html' if f in PUBLIC else 'start.html'
        t = t.replace('href="index.html"', f'href="{home}"')
    else:
        t = t.replace('plan=family', 'plan=basic')
        t = fix(t, rel, 'One plan (PM 2026-11-19, #1241)', '>Family Saved<', '>Basic Saved<')
    # ---- one plan: Basic $9.99/month (PM decision 2026-11-19, PR #1241) ----
    if 'data-plan-name="single"' in t:
        t = fix(t, rel, 'One plan (PM 2026-11-19, #1241)',
                '<span data-plan-name="single" hidden>Single</span><span data-plan-name="family" hidden>Family</span><span data-plan-name="annual" hidden>Single Annual</span>',
                '<span data-plan-name="basic" hidden>Basic</span>')
    if '>Change Plan<' in t:
        t = fix(t, rel, 'One plan: nothing to change, link to the plan instead', '>Change Plan<', '>See the Plan<')
    if f == 'pricing.html':
        s = t.find('<li class="relative flex flex-col rounded-lg border bg-card p-5 shadow-sm', t.find('data-plan-card="single"') + 10)
        s = t.rfind('<li', 0, t.find('data-plan-card="family"'))
        e = t.find('</ul>', t.find('data-plan-card="annual"'))
        e = t.find('</li>', t.find('Start With Single Annual')) + 5
        removed = t[s:e]
        assert 'Family' in removed and 'Single Annual' in removed and removed.count('data-plan-card') == 2
        t = t[:s] + t[e:]
        FIXES.append((rel, 'One plan (PM 2026-11-19, #1241)', 'Family ($19.99/mo) and Single Annual ($99/yr) plan cards', 'removed', 1))
        t = fix(t, rel, 'One plan: Single grid becomes one centred card', '<ul class="grid gap-6 pt-3 md:grid-cols-3">', '<ul class="mx-auto grid max-w-md gap-6 pt-3">')
        t = fix(t, rel, 'One card: no "Most Popular" ribbon (Launch Desk #1241 copy call)', re.escape('<span class="absolute -top-3 left-5">') + r'.*?Most Popular</span></span>', '', regex=True)
        t = fix(t, rel, 'Capacity note Title Case (Launch Desk 11-17 #1161 call 6)', '>1 relationship<', '>1 Relationship<', count=1)
        t = fix(t, rel, 'Plan name Basic (#1241)', '<h3 class="text-lg font-semibold text-primary">Single</h3>', '<h3 class="text-lg font-semibold text-primary">Basic</h3>')
        t = fix(t, rel, 'Plan id basic', 'plan=single', 'plan=basic')
        t = fix(t, rel, 'Plan id basic', 'data-plan-cta="single"', 'data-plan-cta="basic"')
        t = fix(t, rel, 'Plan id basic', 'data-plan-card="single"', 'data-plan-card="basic"')
        t = fix(t, rel, 'CPO decision 2026-11-29: CTA reads "Start Free" (the 7 days start only when the Counterparty accepts) · plan-card CTA', '<span>Start With Single</span>', '<span>Start Free</span>')
        for a, b in [('1 relationship, any template', 'All six stages, from Details to Align'),
                     ('Basic and Advanced Mode', 'Every Relationship Template, fully editable'),
                     ('Align, Chat and Next Step', 'Private answers until you both finish'),
                     ('Invitee never pays', 'The person you invite joins free')]:
            t = fix(t, rel, 'Feature list = website-v2 pricing copy (one plan)', f'<span>{a}</span>', f'<span>{b}</span>')
        t = fix(t, rel, 'Hero = website-v2 pricing copy (one plan)', 'Simple Pricing. Start Free.', 'One Plan. Simple on Purpose.')
        t = fix(t, rel, 'Hero lede (one plan, trial starts on accept)', 'Every plan starts with a 7-day free trial and no card. The trial begins when the other person accepts. The person you invite never pays.',
                'Everything AlignSynch does, for one relationship. Your 7 free days start when the other person accepts. No card to start. The person you invite never pays.')
        t = fix(t, rel, 'Unsure strip (Launch Desk #1241 copy call)', re.escape('Not sure?</span> Start with the most popular: Brother–Sister on the Single plan.'),
                'Not Sure Yet?</span> Try Basic Free for 7 Days. Your Trial Starts When They Accept.', regex=True)
        t = fix(t, rel, 'No "most popular" claim (#1241 copy call)', '<span>Start With the Most Popular</span>', '<span>See the Brother–Sister Template</span>')
    # ---- template page trial panel (Launch Desk 11-19 #1261 copy calls) ----
    if f in ('relationship-template.html', 'relationship-template-public.html'):
        li = '<li class="flex items-start gap-2"><svg class="mt-0.5 size-4 text-billing-ink shrink-0" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
        old = li + '<span>$9.99 / month after, only with a card</span></li>'
        t = fix(t, rel, '§45 trial anchor + price line (Launch Desk #1261 calls 1-2)', old,
                li + '<span>Starts when they accept</span></li>' + li + '<span>Then $9.99 a month, only if you add a card</span></li>', count=1)
    if f == 'relationship-template.html':
        t = fix(t, rel, 'No typed setup minutes; the chip counts answering time, so drop the number (#1261 call 4)', 'Setup takes about 4 minutes.', 'Setup takes a few minutes.')
    if f in ('relationship-template.html', 'relationship-template-public.html'):
        t = fix(t, rel, 'No typed setup minutes in How It Works (#1261 call 4)', 'invite your sibling. About 4 minutes.', 'invite your sibling. Takes a few minutes.', count=1)
    if f == 'relationship-templates.html':
        t = fix(t, rel, 'No typed minutes in a generic catalog step (#1261 call 4)', 'Set it up in about 4 minutes.', 'Set it up in a few minutes.')
    if f in PUBLIC:
        t = public_nav(t, rel, 'Pricing' if f == 'pricing.html' else None)
    t = inject(t, 1)
    open(f'{OUT}/{rel}', 'w', encoding='utf-8').write(t)

# proto.js: plan table -> Basic only; delete-account result copy
pj = open(f'{OUT}/app/assets/proto.js', encoding='utf-8').read()
pj = fix(pj, 'app/assets/proto.js', 'One plan (PM 2026-11-19, #1241)', 'const PLAN_Q = { single: "Single", family: "Family", annual: "Single Annual" };', 'const PLAN_Q = { basic: "Basic" };')
pj = fix(pj, 'app/assets/proto.js', 'One plan (PM 2026-11-19, #1241)', 'const PLANS = { single: ["Single", "$9.99 / month"], family: ["Family", "$19.99 / month"], annual: ["Single Annual", "$99 / year"] };', 'const PLANS = { basic: ["Basic", "$9.99 / month"] };')
pj = fix(pj, 'app/assets/proto.js', 'Delete-account result (Launch Desk 11-26, #1428)', 'toast("Account deleted. You’re signed out.")', 'toast("Your account has been deleted.")')
open(f'{OUT}/app/assets/proto.js', 'w', encoding='utf-8').write(pj)

# bundle 09 patterns page -> app/patterns.html
t = open(f'{B09}/patterns.html', encoding='utf-8').read()
t = re.sub(r'\.\./[0-9]{2}-[a-z0-9.\-]+/', '', t)
t = re.sub(r'(href|src)="(css|js)/', r'\1="assets/', t)
t = re.sub(r'(href|src)="images/', r'\1="', t)
t = t.replace('<script src="https://cdn.tailwindcss.com/3.4.17"></script>', '<script src="assets/tailwind-3.4.17.js"></script>')
t = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*', '', t)
t = re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Inter[^"]*" rel="stylesheet">', '<link rel="stylesheet" href="assets/inter.css">', t)
t = t.replace('href="index.html"', 'href="flow-map.html"')
open(f'{OUT}/app/patterns.html', 'w', encoding='utf-8').write(inject(t, 1))

# ---------- admin-spec/ : bundle 13 ----------
A = OUT + '/admin-spec'
for d in ['css', 'js', 'data', 'images']:
    shutil.copytree(f'{B13}/{d}', f'{A}/{d}')
for f in sorted(os.listdir(B13)):
    if not f.endswith('.html'): continue
    rel = f'admin-spec/{f}'
    t = open(f'{B13}/{f}', encoding='utf-8').read()
    t = t.replace('href="/admin/docs"', 'href="s01-overview.html"')
    t = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*', '', t)
    t = re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Inter[^"]*" rel="stylesheet">', '<link rel="stylesheet" href="../app/assets/inter.css">', t)
    if 'Unfinished Work: TBD' in t:
        t = fix(t, rel, 'Heading copy call (Launch Desk 11-19, #1263)', 'Unfinished Work: TBD', 'Unfinished Work')
    open(f'{OUT}/{rel}', 'w', encoding='utf-8').write(inject(t, 1))

# ---------- site/ : public website v2 ----------
for d in sorted(os.listdir(W)):
    if not re.match(r'0\d-', d): continue
    os.makedirs(f'{OUT}/site/{d}')
    for sub in ['css', 'js', 'images']:
        if os.path.isdir(f'{W}/{d}/{sub}'): shutil.copytree(f'{W}/{d}/{sub}', f'{OUT}/site/{d}/{sub}')
    for f in sorted(os.listdir(f'{W}/{d}')):
        if not f.endswith('.html'): continue
        rel = f'site/{d}/{f}'
        t = open(f'{W}/{d}/{f}', encoding='utf-8').read()
        t = t.replace('href="https://app.alignsynch.com/start"', 'href="../../app/relationship-templates.html"')
        t = t.replace('href="https://app.alignsynch.com/sign-in"', 'href="../../app/start.html"')
        t = t.replace('href="../03-pricing/wireframe.html"', 'href="../../app/pricing.html"')
        CTA = 'CPO decision 2026-11-29: CTA reads "Start Free" (the 7 days start only when the Counterparty accepts)'
        t = fix(t, rel, CTA + ' · header', 'Start <span class="hide-sm">7 Days </span>Free', 'Start Free', count=1)
        t = fix(t, rel, CTA + ' · menu sheet and body CTAs', 'Start 7 Days Free', 'Start Free')
        if 'Start Your 7 Days Free' in t: t = fix(t, rel, CTA + ' · plan-card CTA', 'Start Your 7 Days Free', 'Start Free')
        open(f'{OUT}/{rel}', 'w', encoding='utf-8').write(inject(t, 2))


# ---------- Title Case and plain-language fixes found by tool/qa.py (CPO copy calls, 2026-11-29) ----------
POST = [
 ('app/counterparty-join.html', 'Title Case', '>Not for you? Decline the invitation<', '>Not for You? Decline the Invitation<'),
 ('app/chat.html', 'Title Case', '>Search conversations<', '>Search Conversations<'),
 ('app/wizard.html', 'Title Case', '· Not OK under Full<', '· Not OK Under Full<'),
 ('app/baseline.html', 'Title Case', '· Not OK under Full<', '· Not OK Under Full<'),
 ('app/assets/proto.js', 'Title Case', 'Not OK under Full', 'Not OK Under Full'),
 ('admin-spec/s04-no-access.html', 'Title Case', "<h1>This page isn't here</h1>", "<h1>This Page Isn't Here</h1>"),
 ('admin-spec/s04-no-access.html', 'Plain language on a user-facing 404 (no HTTP jargon)', '<p>404 is the status code the HTTP specification calls Not Found: the server answered, and there is nothing to show at that address.', '<p>We couldn\u2019t find that page. Check the address, or go back home.'),
 ('site/05-contact-support/wireframe.html', 'Title Case', 'Search the docs', 'Search the Docs'),
]
for f in ['admin-spec/s02-validation.html', 'admin-spec/s03-story-07-billing.html', 'admin-spec/s05-annotate.html']:
    if 'Hermes will file it' in open(f'{OUT}/{f}', encoding='utf-8').read():
        POST.append((f, 'Title Case', 'Sent to Triage · Hermes will file it', 'Sent to Triage · Hermes Will File It'))
for f, rule, a, b in POST:
    pth = f'{OUT}/{f}'; t = open(pth, encoding='utf-8').read()
    t = fix(t, f, rule, a, b); open(pth, 'w', encoding='utf-8').write(t)

# ---------- 2.3.0 · one app navigation and one door per destination (UX-NAV-EVAL.md N1–N6) ----------
import glob as _glob
NAV23 = 'CPO decision 2026-11-30 (2.3.0): unified app nav — Home is the Party Dashboard, Settings and Help in the sidebar foot (UX-NAV-EVAL N1)'
LINKC = 'flex h-11 items-center gap-3 rounded-md px-3 text-sm font-medium transition-colors lg:h-9 text-foreground hover:bg-mist'
SVG = lambda d: f'<svg class="size-4 shrink-0" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I_SET = '<path d="M20 7h-9"/><path d="M14 17H5"/><circle cx="17" cy="17" r="3"/><circle cx="7" cy="7" r="3"/>'
I_HELP = '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>'
ROLE_JS = '<script>/* 2.3.0: role-aware doors. A Counterparty never lands on an Initiator page (billing guard). */(function(){function f(){var c=new URLSearchParams(location.search).get("role")==="counterparty"||document.body.getAttribute("data-role")==="counterparty";document.querySelectorAll("[data-href-c]").forEach(function(a){if(!a.dataset.hrefI)a.dataset.hrefI=a.getAttribute("href");a.setAttribute("href",c?a.dataset.hrefC:a.dataset.hrefI);});document.querySelectorAll("[data-hide-c]").forEach(function(a){a.hidden=c;});if(c)document.querySelectorAll("nav a:not([data-href-c])").forEach(function(a){var h=a.getAttribute("href")||"";if(h.slice(-5)===".html"&&h.indexOf("/")<0)a.setAttribute("href",h+"?role=counterparty");});}f();document.addEventListener("click",function(){setTimeout(f,0);},true);})();</script>'
def _foot(mob):
    sr = '' if mob else 'md:sr-only xl:not-sr-only'; j = '' if mob else ' md:justify-center xl:justify-start'
    return (f'<div class="mt-auto space-y-1 border-t pt-2" data-nav-foot>'
            f'<a href="../v22/settings-profile.html" data-href-c="../v22/settings-profile-c.html" title="Settings" class="{LINKC}{j}">{SVG(I_SET)}<span class="{sr}">Settings</span></a>'
            f'<a href="../v22/help.html" data-href-c="../v22/help-c.html" title="Help" class="{LINKC}{j}">{SVG(I_HELP)}<span class="{sr}">Help</span></a></div>')
for pth in sorted(_glob.glob(f'{OUT}/app/*.html')):
    rel = pth[len(OUT) + 1:]; t = open(pth, encoding='utf-8').read(); t0 = t
    if 'aria-label="Dashboard"' in t:
        def _nav(m, mob):
            x = m.group(0)
            x = x.replace('href="start.html"', 'href="../v22/dashboard.html" data-href-c="../v22/dashboard-c.html"').replace('title="Start"', 'title="Home"').replace('>Start</span>', '>Home</span>').replace('<a href="payment.html"', '<a href="payment.html" data-hide-c')
            return x[:-len('</nav>')] + _foot(mob) + '</nav>'
        t = fix(t, rel, NAV23, r'<nav class="flex flex-1 flex-col gap-1 p-3" aria-label="Dashboard">.*?</nav>', lambda m: _nav(m, False), count=1, regex=True)
        t = fix(t, rel, NAV23 + ' (mobile)', r'<nav class="flex flex-col gap-1 p-3" aria-label="Dashboard mobile">.*?</nav>', lambda m: _nav(m, True), count=1, regex=True)
    if 'role="menuitem" tabindex="-1" href="settings.html"' in t:
        t = fix(t, rel, 'CPO decision 2026-11-30 (2.3.0): account menu opens the 2.2 Settings (set2-profile); app/settings.html is superseded (UX-NAV-EVAL N2)', 'role="menuitem" tabindex="-1" href="settings.html"', 'role="menuitem" tabindex="-1" href="../v22/settings-profile.html" data-href-c="../v22/settings-profile-c.html"')
    if 'href="relationship-templates.html?signed-out=1"' in t and 'data-sign-out' in t:
        t = fix(t, rel, '2.3.0: Sign Out lands on the signed-out Sign In screen (auth-sign-in-out)', 'href="relationship-templates.html?signed-out=1" class="flex items-center gap-2 rounded-sm px-2 py-2 text-sm text-foreground hover:bg-mist focus:bg-mist focus:outline-none" data-sign-out', 'href="../v22/sign-in-signed-out.html" class="flex items-center gap-2 rounded-sm px-2 py-2 text-sm text-foreground hover:bg-mist focus:bg-mist focus:outline-none" data-sign-out')
    if rel in ('app/pricing.html', 'app/relationship-templates.html', 'app/relationship-template-public.html'):
        t = fix(t, rel, '2.3.0: public Sign In opens the real Sign In screen (auth-sign-in), not the signed-in Start page (UX-NAV-EVAL N3)', 'href="start.html"', 'href="../v22/sign-in.html"')
    elif rel == 'app/counterparty-join.html':
        t = fix(t, rel, '2.3.0: after joining, the Counterparty goes to their Home (dash-c)', 'href="start.html"', 'href="../v22/dashboard-c.html"')
    elif 'href="start.html"' in t and rel != 'app/start.html':
        t = fix(t, rel, '2.3.0: links to Start go to Home (dash-i)', 'href="start.html"', 'href="../v22/dashboard.html"')
    if rel == 'app/relationship-template-public.html':
        t = fix(t, rel, '2.3.0 onboarding path: Use This Template opens the quick-start modal (onb-modal), which offers Set Up Myself or the Assistant (ONBOARDING-EVAL step 3)', 'href="wizard.html?stage=1&from=public"', 'href="../v22/onboard-modal.html"')
    if 'data-href-c=' in t:
        t = t.replace('</body>', ROLE_JS + '\n</body>', 1)
    if t != t0: open(pth, 'w', encoding='utf-8').write(t)
for pth in sorted(_glob.glob(f'{OUT}/site/*/*.html')):
    rel = pth[len(OUT) + 1:]; t = open(pth, encoding='utf-8').read()
    if '../../app/start.html' in t:
        t = fix(t, rel, '2.3.0: public Sign In opens the real Sign In screen (auth-sign-in) (UX-NAV-EVAL N3)', '../../app/start.html', '../../v22/sign-in.html'); open(pth, 'w', encoding='utf-8').write(t)
# proto.js: keep #decline when the join page sets ?step on load, and mark the declined state in the URL (fixes join-decline badge reading join-s1)
pth = f'{OUT}/app/assets/proto.js'; t = open(pth, encoding='utf-8').read()
t = fix(t, 'app/assets/proto.js', '2.3.0 nit: join-decline badge read join-s1 (step handler dropped #decline)', 'history.replaceState(null, "", location.pathname + "?" + u);', 'history.replaceState(null, "", location.pathname + "?" + u + (focus ? "" : location.hash));')
t = fix(t, 'app/assets/proto.js', '2.3.0 nit: Decline sets #decline so the review badge and shell follow', '$$("[data-decline-hide]").forEach(x => { x.hidden = true; }); const d = $("[data-declined]"); d.hidden = false; $("h2, h1", d)?.focus();', '$$("[data-decline-hide]").forEach(x => { x.hidden = true; }); const d = $("[data-declined]"); d.hidden = false; $("h2, h1", d)?.focus(); history.replaceState(null, "", location.pathname + location.search + "#decline");')
open(pth, 'w', encoding='utf-8').write(t)

# ---------- registry for shell + badges ----------
reg = [{k: v for k, v in r.items() if v not in (None, '')} for r in SCREENS]
groups = [gname for gname, _ in G]
open(f'{OUT}/assets/screens.js', 'w').write('/* Generated by tool/build.py from tool/screens.py. Stable review ids; do not renumber. */\nwindow.AS_SCREENS = ' + json.dumps(reg, ensure_ascii=False, indent=0) + ';\nwindow.AS_GROUPS = ' + json.dumps(groups) + ';\nwindow.AS_SECTIONS = ' + json.dumps(SECTIONS, ensure_ascii=False) + ';\n')
shutil.copy(f'{ROOT}/tool/README.md', f'{OUT}/README.md')
os.makedirs(f'{OUT}/_tool')
for n in sorted(os.listdir(f'{ROOT}/tool')):
    if n.endswith(('.py', '.js', '.css', '.html', '.md')): shutil.copy(f'{ROOT}/tool/{n}', f'{OUT}/_tool/{n}')
for n in ['shell.css', 'shell.js', 'review.js']:
    shutil.copy(f'{ROOT}/tool/{n}', f'{OUT}/assets/{n}')
shutil.copy(f'{ROOT}/tool/index.html', f'{OUT}/index.html')
json.dump(FIXES, open(f'{ROOT}/fixes.json', 'w'), ensure_ascii=False, indent=1)
print('pages', len(pages), 'fixes', len(FIXES), 'screens', len(SCREENS))
