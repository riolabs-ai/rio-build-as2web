#!/usr/bin/env python3
"""Third build step (2.3.0): settings registry, docs map and help, nav model, release gate, email fixes, docs. Runs after tool/v22/build22.py."""
import os, sys, json, shutil, re, glob
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import settings_data, docsmap
ROOT = '/workspace/alignsynch/work/unified'; OUT = ROOT + '/out/spec-prototype-v2-unified'; T = ROOT + '/tool'
n_set = settings_data.write(OUT)
dm = docsmap.build(OUT, settings_data.SETTINGS)
# readable nav model (the generator's kit.py and build.py patches follow this; Phase-2 idea from nav-evaluation-2026-11-23)
NAV = {'version': '2.3.0', 'description': 'One app navigation for every app screen (canonical app/ and v22/). Sections are data: id, label, icon, audience. Shell IA groups live in assets/screens.js (AS_SECTIONS).',
  'public': {'items': ['Home', 'Features', 'Pricing', 'About', 'Blog', 'Support', 'Docs'], 'cta': 'Start Free', 'secondary': 'Sign In → v22/sign-in.html'},
  'app': {'main': [{'id': 'home', 'label': 'Home', 'icon': 'home', 'initiator': 'v22/dashboard.html', 'counterparty': 'v22/dashboard-c.html'},
                   {'id': 'relationships', 'label': 'My Relationships', 'icon': 'users', 'initiator': 'app/my-relationships.html', 'counterparty': 'app/my-relationships.html?role=counterparty'},
                   {'id': 'templates', 'label': 'Templates', 'icon': 'layout', 'initiator': 'app/templates.html', 'counterparty': 'app/templates.html'},
                   {'id': 'chat', 'label': 'Chat', 'icon': 'chat', 'initiator': 'app/chat.html', 'counterparty': 'app/chat.html'},
                   {'id': 'payment', 'label': 'Payment', 'icon': 'card', 'initiator': 'app/payment.html', 'counterparty': None, 'note': 'Initiator only. Hidden for the Counterparty (billing guard).'}],
          'foot': [{'id': 'settings', 'label': 'Settings', 'icon': 'sliders', 'initiator': 'v22/settings-profile.html', 'counterparty': 'v22/settings-profile-c.html', 'note': 'Privacy Center lives under Settings and in the account menu.'},
                   {'id': 'help', 'label': 'Help', 'icon': 'help', 'initiator': 'v22/help.html', 'counterparty': 'v22/help-c.html'}],
          'account_menu': ['Settings', 'Privacy Center', 'Notifications', 'Help', 'Sign Out'],
          'mobile_tabs': ['Home', 'Relationships', 'Chat', 'More (opens the full menu)'],
          'header': ['Breadcrumb (first segments link back)', 'Help for This Page (in-context help, config/help.json)', 'Notifications', 'Account Menu']},
  'superseded': {'app/start.html': 'v22/dashboard.html (Home)', 'app/settings.html': 'v22/settings-profile.html (Settings)'}}
json.dump(NAV, open(OUT + '/config/nav.json', 'w'), ensure_ascii=False, indent=1)
GATE = {'version': '2.3.0', 'rule': 'A change counts as released only after its doc follow-ups are closed. The version bump waits for them.',
  'approved_change': 'Approved by every reviewer AND (a change was requested on it, or it is a setting). Computed by assets/review-store.js (ASR.isApprovedChange).',
  'followups': [{'key': 'decision', 'label': 'Decision Record', 'where': 'VALIDATION.md (CPO or PM Decisions) in project-spec'},
                {'key': 'requirement', 'label': 'Requirement Updated', 'where': 'Spec DEFINED file, or config/settings.json for a setting'},
                {'key': 'help', 'label': 'User Help Updated', 'where': 'as2designui guides and config/help.json'},
                {'key': 'changelog', 'label': 'Changelog Line', 'where': 'CHANGELOG.md'},
                {'key': 'dev', 'label': 'Dev and Implementation Notes', 'where': 'NEXT-VERSION-RECOMMENDATIONS.md or the bundle README'}],
  'bump_allowed_when': 'Review Hub and Release page show ✓ Bump Allowed (zero open follow-ups across the pooled review files for the version).',
  'exceptions': 'None in 2.3.0. A copy-only exception is a grill question for Jaden (GRILL.md).'}
json.dump(GATE, open(OUT + '/config/release-gate.json', 'w'), ensure_ascii=False, indent=1)
# emails: footer links get real production URLs (no "#"), and emails.json says which screen the button opens
OPENS = {'verify-email': 'auth-verified', 'welcome': 'tpl-library', 'magic-link': 'dash-i', 'password-reset': 'auth-reset', 'password-changed': 'set2-security', 'new-sign-in': 'set2-security',
  'invitation': 'join-s1', 'invitation-reminder': 'join-s1', 'invite-expired': 'rd-invited-members', 'counterparty-joined': 'as-answer', 'results-ready': 'align', 'change-proposed': 'rd-live-aspects-c',
  'paused-initiator': 'rd-paused-i-pay', 'paused-counterparty': 'rd-paused-c', 'resumed-counterparty': 'rd-live-c', 'trial-ending': 'rd-trial-payment', 'extra-week-started': 'rd-extra-week', 'extra-week-ending': 'bill-extra',
  'receipt': 'pay-billing', 'renewal-upcoming': 'bill-renewal', 'payment-failed': 'bill-failed', 'payment-final': 'bill-final', 'cancelled': 'bill-cancelled', 'win-back': 'bill-winback', 'reactivated': 'bill-reactivated',
  'export-ready': 'set2-export-ready', 'deletion-scheduled': 'acct-deletion-scheduled', 'deletion-reminder': 'acct-deletion-scheduled', 'account-deleted': 'acct-deleted', 'relationship-closed-counterparty': 'dash-c'}
ej = json.load(open(OUT + '/emails/emails.json'))
for e in ej['emails']: e['opens'] = OPENS.get(e['id'])
ej['version'] = '2.3.0'; json.dump(ej, open(OUT + '/emails/emails.json', 'w'), ensure_ascii=False, indent=1)
FOOT = {'Email Settings': 'https://alignsynch.com/settings/notifications', 'Privacy Center': 'https://alignsynch.com/privacy', 'Help': 'https://alignsynch.com/help'}
nf = 0
for f in glob.glob(OUT + '/emails/*.html'):
    t = open(f, encoding='utf-8').read(); t0 = t
    for lbl, url in FOOT.items(): t = t.replace(f'<a href="#" style="color:#276a80">{lbl}', f'<a href="{url}" style="color:#276a80">{lbl}')
    if t != t0: nf += 1; open(f, 'w', encoding='utf-8').write(t)
# docs at the root
for f in glob.glob(H + '/docs/*.md'): shutil.copy(f, OUT + '/' + os.path.basename(f))
import review_doc; open(OUT + '/AlignSynch-v2.3-Review-Changes.md', 'w').write(review_doc.DOC); open('/workspace/alignsynch/review/AlignSynch-v2.3-Review-Changes.md', 'w').write(review_doc.DOC)
shutil.copytree(H, OUT + '/_tool/v23', ignore=shutil.ignore_patterns('__pycache__'), dirs_exist_ok=True)
print(json.dumps(dict(settings=n_set, docsmap=dm, emails_footer_fixed=nf)))
