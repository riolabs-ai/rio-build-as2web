"""2.3.0 IA for the reviewer shell: journey-based groups in two sections. Ids never change (reviews key on them)."""
import re
SECTIONS = [('Product Screens', ['Website', 'Get Started · Initiator', 'Sign In and Account Access', 'Join · Counterparty', 'Home and Relationships', 'Relationship Detail',
                                 'Answer and Align', 'Chat', 'Templates', 'Payment · Initiator Only', 'Settings, Privacy and Data', 'Help and Support', 'System States', 'Lifecycle Emails']),
            ('Build and Review', ['Studio · Review, Settings and Docs', 'Admin and Project Spec', 'Design Reference'])]
ORDER = [g for _, gs in SECTIONS for g in gs]
RULES = [
 (r'^pub-|^tpl-not-found-pub$|^touch-og$', 'Website'),
 (r'^onb-|^wiz-|^auth-(sign-up|verify|verified)$', 'Get Started · Initiator'),
 (r'^auth-', 'Sign In and Account Access'),
 (r'^join-|^prv-consent$|^err-invite-|^dash-c-first$', 'Join · Counterparty'),
 (r'^dash-|^app-|^notif', 'Home and Relationships'),
 (r'^rd-live-card$', 'Payment · Initiator Only'),
 (r'^rd-', 'Relationship Detail'),
 (r'^as-|^align$', 'Answer and Align'),
 (r'^chat-', 'Chat'),
 (r'^tpl-|^tb-', 'Templates'),
 (r'^pay-|^bill-', 'Payment · Initiator Only'),
 (r'^set|^acct-|^prv-', 'Settings, Privacy and Data'),
 (r'^sup-', 'Help and Support'),
 (r'^err-', 'System States'),
 (r'^em-', 'Lifecycle Emails'),
 (r'^st-', 'Studio · Review, Settings and Docs'),
 (r'^adm-', 'Admin and Project Spec'),
 (r'^ds-', 'Design Reference'),
]
SUPERSEDED = {'app-start': 'Superseded in 2.3.0 by dash-i (Home). Kept as the 2.0.0 spec baseline.',
              'set-account': 'Superseded in 2.3.0 by the Settings screens (set2-*). Kept as the 2.0.0 spec baseline.'}
def group_of(sid):
    for rx, g in RULES:
        if re.search(rx, sid): return g
    raise KeyError(sid)
def regroup(screens):
    for s in screens:
        s['group'] = group_of(s['id'])
        if s['id'] in SUPERSEDED: s['note'] = (s.get('note', '') + ' ' + SUPERSEDED[s['id']]).strip(); s['superseded_by'] = 'dash-i' if s['id'] == 'app-start' else 'set2-profile'
    screens.sort(key=lambda s: ORDER.index(s['group']))  # stable within group
    return screens
FIRST = ['pub-home', 'pub-how-it-works', 'pub-features', 'pub-pricing', 'pub-templates', 'pub-template-page', 'pub-templates-from-pricing',
         'onb-modal', 'auth-sign-up', 'auth-verify', 'auth-verified', 'onb-member', 'onb-assist-s1', 'onb-assist-s2', 'onb-assist-s3', 'onb-assist-s4', 'onb-assist-s5',
         'join-s1', 'join-s2', 'join-s3', 'prv-consent', 'dash-c-first', 'join-landed', 'join-decline',
         'dash-i-first', 'dash-i', 'dash-c', 'app-myrel', 'app-myrel-empty', 'dash-admin', 'notif', 'notif-c', 'notif-empty', 'app-start',
         'pay-billing', 'bill-trial', 'bill-extra', 'bill-card-added', 'rd-live-card', 'bill-renewal', 'bill-failed', 'bill-final', 'bill-cancel', 'bill-cancelled', 'bill-winback', 'bill-reactivated', 'pay-c', 'bill-c-guard',
         'st-review', 'st-settings-system', 'st-settings-account', 'st-settings-user', 'st-settings-relationship', 'st-docs', 'st-release']
def regroup_sorted(screens):
    screens = regroup(screens)
    idx = {s['id']: i for i, s in enumerate(screens)}
    return sorted(screens, key=lambda s: (ORDER.index(s['group']), FIRST.index(s['id']) if s['id'] in FIRST else 999, idx[s['id']]))
