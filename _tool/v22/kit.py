"""HTML helpers for the v2.2 screens. Same Tailwind classes and tokens as the canonical v2 prototype (bundle 09)."""
import html as H, json
from tokens import resolve
E = H.escape
ICON = {
 'home': '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'layout': '<rect width="18" height="7" x="3" y="3" rx="1"/><rect width="9" height="7" x="3" y="14" rx="1"/><rect width="5" height="7" x="16" y="14" rx="1"/>',
 'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'card': '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/>',
 'bell': '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
 'sliders': '<path d="M20 7h-9"/><path d="M14 17H5"/><circle cx="17" cy="17" r="3"/><circle cx="7" cy="7" r="3"/>',
 'out': '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5"/><path d="M21 12H9"/>',
 'menu': '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
 'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'help': '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.7 9a1 1 0 0 1-.7 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1z"/>',
 'lock': '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 'eye': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'eyeoff': '<path d="M9.9 4.2A10 10 0 0 1 12 4c6.5 0 10 8 10 8a17 17 0 0 1-2.2 3.2"/><path d="M6.6 6.6C3.6 8.6 2 12 2 12s3.5 8 10 8a10 10 0 0 0 5.4-1.6"/><path d="m2 2 20 20"/><path d="M14.1 14.1a3 3 0 0 1-4.2-4.2"/>',
 'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
 'trash': '<path d="M3 6h18"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"/><path d="M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'checkc': '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'alert': '<circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
 'pause': '<rect x="14" y="4" width="4" height="16" rx="1"/><rect x="6" y="4" width="4" height="16" rx="1"/>',
 'play': '<polygon points="6 3 20 12 6 21 6 3"/>',
 'monitor': '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
 'phone': '<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>',
 'key': '<path d="m15.5 7.5 2.3 2.3a1 1 0 0 0 1.4 0l2.1-2.1a1 1 0 0 0 0-1.4L19 4"/><path d="m21 2-9.6 9.6"/><circle cx="7.5" cy="15.5" r="5.5"/>',
 'sparkle': '<path d="M12 3v3"/><path d="M12 18v3"/><path d="M3 12h3"/><path d="M18 12h3"/><path d="m5.6 5.6 2.1 2.1"/><path d="m16.3 16.3 2.1 2.1"/><path d="m5.6 18.4 2.1-2.1"/><path d="m16.3 7.7 2.1-2.1"/>',
 'file': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
 'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'back': '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
 'refresh': '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
 'wifi': '<path d="M12 20h.01"/><path d="M8.5 16.4a5 5 0 0 1 7 0"/><path d="M2 8.8a15 15 0 0 1 4.2-2.7"/><path d="M10.7 5.1A15 15 0 0 1 22 8.8"/><path d="M5 12.9a10 10 0 0 1 5.2-2.7"/><path d="M19 12.9a10 10 0 0 0-2-1.5"/><path d="m2 2 20 20"/>',
 'compass': '<circle cx="12" cy="12" r="10"/><polygon points="16.2 7.8 14.1 14.1 7.8 16.2 9.9 9.9 16.2 7.8"/>',
 'heart': '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'edit': '<path d="M12 20h9"/><path d="M16.4 3.6a2.1 2.1 0 1 1 3 3L7 19l-4 1 1-4Z"/>',
 'flag': '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/>',
 'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C10 3 12 8 12 8s2-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
}
def ic(n, cls='size-4 shrink-0'):
    return f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

def t(s):  # token-backed text: baked default + live re-render
    return f'<span data-t="{E(s)}">{E(resolve(s))}</span>'
def r(s): return resolve(s)

BTN = 'inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 h-11 px-4 lg:h-10'
V = {'primary': 'bg-action text-action-foreground hover:bg-action-hover', 'outline': 'border border-input bg-background text-foreground hover:bg-mist',
     'ghost': 'text-primary hover:bg-mist', 'quiet': 'text-deep underline underline-offset-4 hover:text-primary px-0 h-auto lg:h-auto'}
def btn(label, href=None, v='primary', icon=None, attrs='', full=False, cls=''):
    c = f'{BTN} {V[v]} {"w-full" if full else ""} {cls}'
    inner = (ic(icon) if icon else '') + f'<span>{label}</span>'
    if href: return f'<a href="{href}" class="{c}" {attrs}>{inner}</a>'
    return f'<button type="button" class="{c}" {attrs}>{inner}</button>'
def submit(label, full=True): return f'<button type="submit" class="{BTN} {V["primary"]} {"w-full" if full else ""}"><span>{label}</span></button>'

TONE = {'synch': 'bg-synch-tint text-synch border-synch/30', 'small-gap': 'bg-small-gap-tint text-small-gap border-small-gap/30', 'gap': 'bg-gap-tint text-gap border-gap/30',
        'status': 'bg-status-chip text-deep border-status-line', 'billing': 'bg-billing-chip text-billing-ink border-billing-line', 'neutral': 'bg-mist text-muted-foreground border-border',
        'initiator': 'bg-initiator-tint text-initiator-ink border-initiator-line', 'counterparty': 'bg-counterparty-tint text-counterparty-ink border-counterparty-line'}
def chip(word, tone='neutral', icon='●'):
    return f'<span class="inline-flex items-center gap-1 whitespace-nowrap rounded-full border px-2 py-0.5 text-xs font-semibold {TONE[tone]}" data-qh="components/ui/badge (status)"><span aria-hidden="true">{icon}</span>{word}</span>'
NOTE = {'status': 'border-status-line bg-status text-foreground', 'billing': 'border-billing-line bg-billing text-foreground', 'gap': 'border-gap/30 bg-gap-tint text-foreground',
        'small-gap': 'border-small-gap/30 bg-small-gap-tint text-foreground', 'synch': 'border-synch/30 bg-synch-tint text-foreground', 'neutral': 'border-border bg-mist text-foreground'}
NOTE_ICON = {'status': ('alert', 'text-deep'), 'billing': ('card', 'text-billing-ink'), 'gap': ('alert', 'text-gap'), 'small-gap': ('pause', 'text-small-gap'), 'synch': ('checkc', 'text-synch'), 'neutral': ('lock', 'text-muted-foreground')}
def note(title, body, tone='status', actions='', icon=None):
    i, ic_c = NOTE_ICON[tone]; i = icon or i
    return (f'<div class="flex gap-3 rounded-lg border p-4 {NOTE[tone]}" role="note">{ic(i, "mt-0.5 size-5 shrink-0 " + ic_c)}<div class="min-w-0 flex-1 space-y-1">'
            f'<p class="font-semibold text-primary">{title}</p><div class="text-sm text-foreground">{body}</div>{f"<div class=\'flex flex-wrap gap-2 pt-2\'>{actions}</div>" if actions else ""}</div></div>')
def card(inner, title=None, sub=None, foot=None, cls='', id=None, tone=''):
    head = f'<div class="p-4 lg:px-6 lg:pt-5"><h2 {f"id={id}-t" if id else ""} class="text-base font-semibold text-primary">{title}</h2>{f"<p class=\'mt-0.5 text-sm text-muted-foreground\'>{sub}</p>" if sub else ""}</div>' if title else ''
    body = f'<div class="space-y-4 px-4 pb-4 lg:px-6 {"" if title else "pt-4 lg:pt-5"}">{inner}</div>'
    f = f'<div class="flex flex-wrap justify-end gap-2 border-t p-4 lg:px-6">{foot}</div>' if foot else ''
    return f'<section class="rounded-lg border {tone or "bg-card"} shadow-sm {cls}" {f"id={id}" if id else ""} data-qh="components/ui/card">{head}{body}{f}</section>'
INPUT = 'flex h-11 w-full rounded-md border border-input bg-background px-3 text-sm placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring lg:h-10'
def field(id, label, type='text', value='', ph='', hint='', attrs='', req=False, err=''):
    return (f'<div class="space-y-1.5" data-qh="components/ui/input + label"><label for="{id}" class="text-sm font-medium text-foreground">{label}</label>'
            f'<input id="{id}" type="{type}" value="{E(value)}" placeholder="{E(ph)}" class="{INPUT}" {"required" if req else ""} {f"aria-describedby={id}-h" if hint else ""} {attrs}>'
            + (f'<p class="text-xs text-muted-foreground" id="{id}-h">{hint}</p>' if hint else '')
            + (f'<p class="flex items-center gap-1 text-xs font-medium text-gap" data-err="{id}" hidden>{ic("alert", "size-3.5")}{err}</p>' if err else '') + '</div>')
def select(id, label, opts, val=None, hint='', attrs=''):
    o = ''.join(f'<option value="{E(k)}" {"selected" if k == val else ""}>{E(v)}</option>' for k, v in opts)
    return (f'<div class="space-y-1.5"><label for="{id}" class="text-sm font-medium text-foreground">{label}</label><select id="{id}" class="{INPUT}" {attrs}>{o}</select>'
            + (f'<p class="text-xs text-muted-foreground">{hint}</p>' if hint else '') + '</div>')
def toggle(id, label, desc='', on=True, attrs=''):
    return (f'<div class="flex items-start justify-between gap-4 py-3"><div class="min-w-0"><label for="{id}" class="text-sm font-medium text-foreground">{label}</label>'
            f'{f"<p class=\'mt-0.5 text-xs text-muted-foreground\'>{desc}</p>" if desc else ""}</div>'
            f'<input id="{id}" type="checkbox" role="switch" class="mt-0.5 size-5 shrink-0 accent-[hsl(var(--action))]" {"checked" if on else ""} {attrs}></div>')
def avatar(ini, who='initiator', size='size-9'):
    return f'<span class="flex {size} shrink-0 items-center justify-center rounded-full bg-{who}-solid text-sm font-semibold text-white" aria-hidden="true">{ini}</span>'
def page_head(kicker, title, sub='', actions='', icon='sliders'):
    return (f'<section class="overflow-hidden rounded-lg border bg-card shadow-sm" data-qh="components/layout/page-header"><div class="flex h-1" aria-hidden="true"><span class="flex-1 bg-action"></span><span class="w-1/4 bg-deep/60"></span><span class="w-1/6 bg-accent/50"></span></div>'
            f'<div class="flex flex-col gap-4 p-5 lg:flex-row lg:items-end lg:justify-between lg:p-6"><div class="min-w-0 space-y-2"><p class="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-deep">{ic(icon)}{kicker}</p>'
            f'<h1 class="text-2xl font-bold tracking-tight text-primary xxl:text-3xl">{title}</h1>{f"<p class=\'text-base text-foreground\'>{sub}</p>" if sub else ""}</div>'
            f'{f"<div class=\'flex flex-wrap gap-2\'>{actions}</div>" if actions else ""}</div></section>')
def dialog(id, title, body, actions, open_=False, alert=False, size='max-w-md'):
    return (f'<div id="{id}" data-dialog class="fixed inset-0 z-50 flex items-end justify-center p-0 sm:items-center sm:p-4" {"" if open_ else "hidden"}>'
            f'<div class="absolute inset-0 bg-primary/40" data-dialog-close></div>'
            f'<div role="{"alertdialog" if alert else "dialog"}" aria-modal="true" aria-labelledby="{id}-t" class="relative w-full {size} rounded-t-lg border bg-background p-5 shadow-lg sm:rounded-lg lg:p-6" data-qh="components/ui/dialog">'
            f'<h2 id="{id}-t" class="text-lg font-semibold text-primary">{title}</h2><div class="mt-2 space-y-3 text-sm text-foreground">{body}</div>'
            f'<div class="mt-5 flex flex-col-reverse gap-2 sm:flex-row sm:justify-end">{actions}</div></div></div>')
def tabs(items, cur):
    return ('<nav class="-mx-1 flex gap-1 overflow-x-auto border-b px-1 scrollbar-none" aria-label="Sections">' + ''.join(
        f'<a href="{h}" class="whitespace-nowrap border-b-2 px-3 py-2.5 text-sm font-medium {"border-action text-primary" if k == cur else "border-transparent text-muted-foreground hover:text-primary"}" {"aria-current=page" if k == cur else ""}>{lbl}</a>'
        for k, lbl, h in items) + '</nav>')
def dl(rows):
    return '<dl class="divide-y">' + ''.join(f'<div class="flex flex-col gap-0.5 py-2.5 sm:flex-row sm:justify-between sm:gap-4"><dt class="text-muted-foreground">{a}</dt><dd class="font-medium text-foreground sm:text-right">{b}</dd></div>' for a, b in rows) + '</dl>'

# ---------- chrome ----------
HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · AlignSynch v2.3 prototype</title>
<link rel="icon" href="{a}alignsynch-icon.png">
<link rel="stylesheet" href="{a}assets/inter.css">
<link rel="stylesheet" href="{a}assets/tokens.css">
<script src="{a}assets/tailwind-3.4.17.js"></script>
<script src="{a}assets/tw-config.js"></script>
</head>
'''
SKIP = '<a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-md focus:bg-action focus:px-4 focus:py-2 focus:text-action-foreground">Skip to Content</a>'
LOGO = '<img src="{a}alignsynch-icon.png" alt="" class="size-8"><span class="text-lg font-bold tracking-tight text-primary">Align<span class="font-normal text-muted-foreground">Synch</span></span>'
TAIL = '<script src="{k}v22/kit.js"></script><script src="{k}assets/screens.js"></script><script src="{k}assets/review.js"></script>\n</body>\n</html>\n'

# ---------- 2.3.0 unified app navigation (config/nav.json is the readable copy) ----------
def nav_items(role, a='../app/'):
    c = role == 'counterparty'
    main = [('start', 'Home', 'dashboard-c.html' if c else 'dashboard.html', 'home'),
            ('rel', 'My Relationships', f'{a}my-relationships.html' + ('?role=counterparty' if c else ''), 'users'),
            ('tpl', 'Templates', f'{a}templates.html', 'layout'),
            ('chat', 'Chat', f'{a}chat.html', 'chat')]
    if not c: main.append(('pay', 'Payment', f'{a}payment.html', 'card'))
    foot = [('settings', 'Settings', 'settings-profile-c.html' if c else 'settings-profile.html', 'sliders'),
            ('help', 'Help', 'help-c.html' if c else 'help.html', 'help')]
    return main, foot
CRUMB_HREF = {'Home': ('dashboard.html', 'dashboard-c.html'), 'My Relationships': ('../app/my-relationships.html', '../app/my-relationships.html?role=counterparty'), 'Templates': ('../app/templates.html', '../app/templates.html'),
              'Payment': ('../app/payment.html', None), 'Settings': ('settings-profile.html', 'settings-profile-c.html'), 'Privacy Center': ('privacy-center.html', 'privacy-center-c.html'),
              'Help': ('help.html', 'help-c.html'), 'Help and Support': ('help.html', 'help-c.html'), 'Notifications': ('notifications.html', 'notifications-c.html'), 'Assessment': ('../app/assessment.html', '../app/assessment.html?role=counterparty')}
def crumb_html(crumbs, role):
    if not crumbs: return ''
    parts = [x.strip() for x in crumbs.split('›')]
    out = []
    for i, x in enumerate(parts):
        h = CRUMB_HREF.get(x); h = h and h[1 if role == 'counterparty' else 0]
        if i < len(parts) - 1 and h: out.append(f'<a href="{h}" class="hover:text-primary hover:underline">{x}</a>')
        else: out.append(f'<span {"aria-current=page" if i == len(parts) - 1 else ""} class="{"font-medium text-foreground" if i == len(parts) - 1 else ""}">{x}</span>')
    return '<nav aria-label="Breadcrumb" class="truncate">' + ' <span aria-hidden="true">›</span> '.join(out) + '</nav>'

def app_nav(role, active, a):
    main, foot = nav_items(role, a)
    def link(k, l, h, i, mob):
        cur = k == active
        c = 'flex h-11 items-center gap-3 rounded-md px-3 text-sm font-medium transition-colors lg:h-9 ' + ('bg-nav-active text-action-foreground' if cur else 'text-foreground hover:bg-mist') + ('' if mob else ' md:justify-center xl:justify-start')
        return f'<a href="{h}" title="{l}" class="{c}" {"aria-current=page" if cur else ""}>{ic(i)}<span class="{"" if mob else "md:sr-only xl:not-sr-only"}">{l}</span></a>'
    def block(mob):
        return (''.join(link(*x, mob) for x in main) + f'<div class="mt-auto space-y-1 border-t pt-2" data-nav-foot>' + ''.join(link(*x, mob) for x in foot) + '</div>')
    return [block(False), block(True)]

def tabbar(role, active):
    main, foot = nav_items(role)
    items = [main[0], main[1], main[3], ('more', 'More', '#', 'menu')]
    act = active if active in ('start', 'rel', 'chat') else ('more' if active else '')
    def it(k, l, h, i):
        cur = k == act
        attrs = 'data-nav-open aria-haspopup="dialog"' if k == 'more' else ''
        tag = 'button type="button"' if k == 'more' else f'a href="{h}"'
        end = 'button' if k == 'more' else 'a'
        return (f'<{tag} {attrs} class="flex min-h-14 flex-1 flex-col items-center justify-center gap-0.5 text-[11px] font-medium {"text-primary" if cur else "text-muted-foreground"}" {"aria-current=page" if cur and k != "more" else ""}>'
                f'<span class="flex h-7 w-12 items-center justify-center rounded-full {"bg-status-chip" if cur else ""}">{ic(i, "size-5")}</span>{l.replace("My Relationships", "Relationships")}</{end}>')
    return (f'<nav aria-label="Tabs" data-tabbar class="fixed inset-x-0 bottom-0 z-40 flex border-t bg-background/95 pb-[env(safe-area-inset-bottom)] backdrop-blur md:hidden" data-qh="components/layout/tab-bar (2.3.0)">'
            + ''.join(it(*x) for x in items) + '</nav>')

def app_page(title, main, *, role='initiator', active='', a='../app/', k='../', crumbs='', width='max-w-3xl', banner='', body_attr=''):
    me = ('MR', 'Marcus Reyes', 'marcus.reyes@example.com', 'initiator') if role == 'initiator' else ('ER', 'Elena Reyes', 'elena.reyes@example.com', 'counterparty')
    c = role == 'counterparty'
    crumbs = crumbs.replace('Start', 'Home') if crumbs else crumbs
    desk, mob = app_nav(role, active, a)
    logo = LOGO.format(a=a)
    home = 'dashboard-c.html' if c else 'dashboard.html'
    sfx = '-c' if c else ''
    menu = [('Settings', f'settings-profile{sfx}.html', 'sliders'), ('Privacy Center', f'privacy-center{sfx}.html', 'shield'), ('Notifications', f'notifications{sfx}.html', 'bell'), ('Help', f'help{sfx}.html', 'help'), ('Sign Out', 'sign-in-signed-out.html', 'out')]
    return (HEAD.format(title=title, a=a) + f'<body class="bg-mist text-sm text-foreground" data-role="{role}" {body_attr}>\n{SKIP}\n<div class="flex min-h-screen" data-qh="components/layout/main-layout">'
      f'<div class="hidden shrink-0 border-r bg-background md:block md:w-16 xl:w-60"><aside class="sticky top-0 flex h-screen flex-col" data-qh="components/layout/sidebar">'
      f'<a href="{home}" class="flex h-14 items-center gap-2 border-b px-4 md:justify-center xl:justify-start [&>span]:md:hidden [&>span]:xl:inline" aria-label="AlignSynch Home">{logo}</a>'
      f'<nav class="flex flex-1 flex-col gap-1 p-3" aria-label="Dashboard">{desk}</nav></aside></div>'
      f'<div id="mnav" class="fixed inset-0 z-50 md:hidden" hidden data-qh="components/ui/sheet"><div class="absolute inset-0 bg-primary/40" data-nav-close></div>'
      f'<div class="absolute inset-y-0 left-0 flex w-72 flex-col bg-background shadow-lg"><div class="flex h-16 items-center justify-between border-b px-4"><span class="flex items-center gap-2">{logo}</span>'
      f'<button type="button" class="inline-flex size-10 items-center justify-center rounded-md text-primary hover:bg-mist" data-nav-close aria-label="Close Menu">{ic("x")}</button></div>'
      f'<nav class="flex flex-1 flex-col gap-1 p-3" aria-label="Dashboard Mobile">{mob}</nav></div></div>'
      f'<div class="flex min-w-0 flex-1 flex-col">'
      f'<header class="sticky top-0 z-30 flex h-14 items-center gap-2 border-b bg-background/95 px-3 backdrop-blur lg:px-6" data-qh="components/layout/header">'
      f'<a href="{home}" class="flex items-center md:hidden" aria-label="AlignSynch Home"><img src="{a}alignsynch-icon.png" alt="" class="size-7"></a>'
      f'<div class="min-w-0 flex-1 truncate text-sm text-muted-foreground">{crumb_html(crumbs, role)}</div>'
      f'<div class="relative" data-help-pop><button type="button" class="inline-flex size-10 items-center justify-center rounded-md text-primary hover:bg-mist" aria-haspopup="dialog" aria-expanded="false" aria-label="Help for This Page" data-help-btn>{ic("help", "size-5")}</button></div>'
      f'<a href="notifications{sfx}.html" class="relative inline-flex size-10 items-center justify-center rounded-md text-primary hover:bg-mist" aria-label="Notifications, 2 Unread">{ic("bell", "size-5")}<span class="absolute right-2.5 top-2.5 size-2 rounded-full bg-accent ring-2 ring-background"></span></a>'
      f'<div class="relative" data-qh="components/ui/dropdown-menu (account)"><button type="button" class="rounded-full focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring" aria-haspopup="menu" aria-expanded="false" aria-label="Account Menu" data-menu-btn>{avatar(me[0], me[3])}</button>'
      f'<div role="menu" aria-label="Account" class="absolute right-0 top-full z-40 mt-2 w-64 rounded-md border bg-background p-1 shadow-md" data-menu hidden><div class="border-b px-2 pb-2 pt-1.5"><p class="text-sm font-semibold text-foreground">{me[1]}</p><p class="truncate text-xs text-muted-foreground">{me[2]}</p></div>'
      + ''.join(f'<a role="menuitem" href="{h}" class="mt-1 flex items-center gap-2 rounded-sm px-2 py-2 text-sm text-foreground hover:bg-mist">{ic(i, "size-4 text-muted-foreground")}{l}</a>' for l, h, i in menu)
      + f'</div></div></header>{banner}'
      f'<main id="main" class="mx-auto w-full max-w-content flex-1 px-4 pb-24 pt-5 md:pb-5 lg:px-6"><div class="mx-auto {width} space-y-4">{main}</div></main></div></div>\n'
      + tabbar(role, active) + '\n'
      + TAIL.format(k=k))

def public_page(title, main, *, a='../app/', k='../', current=''):
    S = '../site/'
    nav = [('Home', S + '01-home/index.html'), ('Features', S + '02-features/wireframe.html'), ('Pricing', a + 'pricing.html'), ('About', S + '04-about/wireframe.html'),
           ('Blog', S + '06-blog/wireframe.html'), ('Support', S + '05-contact-support/wireframe.html'), ('Docs', 'https://alignsynch-v2-docs-preview.vercel.app/')]
    def ln(n, h, mob=False):
        ext = h.startswith('http'); cur = n == current
        c = 'flex h-11 items-center rounded-md px-3 text-base font-medium text-foreground hover:bg-mist' if mob else 'rounded-md px-3 py-2 text-sm font-medium hover:bg-mist ' + ('text-primary underline decoration-accent decoration-2 underline-offset-8' if cur else 'text-foreground')
        return f'<a href="{h}" class="{c}" {"target=_blank rel=noopener" if ext else ""} {"aria-current=page" if cur else ""}>{n}{" ↗" if ext else ""}</a>'
    logo = LOGO.format(a=a)
    return (HEAD.format(title=title, a=a) + f'<body class="bg-background text-sm text-foreground">\n{SKIP}\n'
      f'<header class="sticky top-0 z-30 border-b bg-background/95 backdrop-blur"><div class="mx-auto flex h-16 max-w-content items-center gap-2 px-4 lg:px-6">'
      f'<a href="{S}01-home/index.html" class="flex items-center gap-2" aria-label="AlignSynch home">{logo}</a>'
      f'<nav class="ml-6 hidden items-center gap-1 lg:flex" aria-label="Main">{"".join(ln(n, h) for n, h in nav)}</nav>'
      f'<div class="ml-auto flex items-center gap-2"><a href="sign-in.html" class="hidden rounded-md px-3 py-2 text-sm font-medium text-foreground hover:bg-mist sm:inline-flex">Sign In</a>{btn("Start Free", a + "relationship-templates.html")}'
      f'<button type="button" class="inline-flex size-10 items-center justify-center rounded-md text-primary hover:bg-mist lg:hidden" data-nav-open aria-label="Open Menu">{ic("menu", "size-5")}</button></div></div>'
      f'<nav id="mnav" class="border-t px-4 pb-3 lg:hidden" hidden aria-label="Main Mobile">{"".join(ln(n, h, True) for n, h in nav)}{ln("Sign In", "sign-in.html", True)}</nav></header>'
      f'<main id="main">{main}</main>{public_footer(a)}\n' + TAIL.format(k=k))

def public_footer(a='../app/'):
    S = '../site/'
    return (f'<footer class="border-t bg-paper"><div class="mx-auto grid max-w-content gap-6 px-4 py-8 text-sm sm:grid-cols-3 lg:px-6">'
            f'<div class="space-y-2"><p class="flex items-center gap-2 font-semibold text-primary">{ic("shield", "size-4 text-deep")}Private by Design</p><p class="text-muted-foreground">{t("{{copy.sealed}} {{copy.no_sell}}")}</p></div>'
            f'<nav aria-label="Trust" class="flex flex-col gap-1.5"><a class="text-deep hover:underline" href="trust.html">Privacy and Safety</a><a class="text-deep hover:underline" href="{S}07-legal/wireframe-privacy.html">Privacy Policy</a><a class="text-deep hover:underline" href="{S}07-legal/wireframe.html">Terms</a></nav>'
            f'<nav aria-label="Help" class="flex flex-col gap-1.5"><a class="text-deep hover:underline" href="help.html">Help Center</a><a class="text-deep hover:underline" href="{S}05-contact-support/wireframe.html">Contact Support</a><a class="text-deep hover:underline" href="https://alignsynch-v2-docs-preview.vercel.app/" target="_blank" rel="noopener">Docs ↗</a></nav>'
            f'</div></footer>')

def auth_page(title, main, *, a='../app/', k='../', aside=True):
    logo = LOGO.format(a=a)
    side = (f'<aside class="hidden flex-col justify-between bg-primary p-10 text-primary-foreground lg:flex lg:w-[26rem]">'
            f'<div class="space-y-5"><p class="text-xs font-semibold uppercase tracking-wider text-pale">Private by Design</p><h2 class="text-2xl font-bold">You Each Answer in Private.</h2>'
            f'<ul class="space-y-3 text-sm text-pale">' + ''.join(f'<li class="flex gap-2">{ic(i, "mt-0.5 size-4 shrink-0")}<span>{x}</span></li>' for i, x in [
               ('lock', t('{{copy.sealed}}')), ('eyeoff', 'Nobody else sees your relationships. Not other members, not advertisers.'), ('download', 'Download or delete your data any time from Settings.')])
            + '</ul></div><p class="text-xs text-pale">' + t('{{copy.no_sell}}') + '</p></aside>') if aside else ''
    return (HEAD.format(title=title, a=a) + f'<body class="bg-paper text-sm text-foreground">\n{SKIP}\n<div class="flex min-h-screen">{side}'
            f'<div class="flex min-w-0 flex-1 flex-col"><header class="flex h-16 items-center justify-between px-4 lg:px-8"><a href="../site/01-home/index.html" class="flex items-center gap-2" aria-label="AlignSynch home">{logo}</a>'
            f'<a href="help.html" class="text-sm font-medium text-deep hover:underline">Help</a></header>'
            f'<main id="main" class="flex flex-1 items-start justify-center px-4 pb-10 pt-4 sm:items-center"><div class="w-full max-w-md space-y-4">{main}</div></main></div></div>\n' + TAIL.format(k=k))

def bare_page(title, main, *, a='../app/', k='../', bg='bg-paper'):
    return HEAD.format(title=title, a=a) + f'<body class="{bg} text-sm text-foreground">\n{SKIP}\n<main id="main">{main}</main>\n' + TAIL.format(k=k)
