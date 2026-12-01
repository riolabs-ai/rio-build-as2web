"""Lifecycle flow routines as plain JSON (flows/<id>.json) plus generated diagrams (flows/diagrams/<id>.svg and .mmd).
Each flow is an SOP: trigger, steps, branches, configurable parameters, linked artifacts and acceptance tests."""
import json, os, html
def S(id, type, label, nxt=None, screen=None, email=None, detail=''):
    d = dict(id=id, type=type, label=label)
    if detail: d['detail'] = detail
    if screen: d['screen'] = screen
    if email: d['email'] = email
    d['next'] = [{'to': n} if isinstance(n, str) else {'to': n[0], 'when': n[1]} for n in (nxt or [])]
    return d
def F(id, name, owner, trigger, purpose, config, steps, artifacts, tests, status='in-review'):
    return dict(id=id, name=name, version='2.2.0', status=status, owner=owner, trigger=trigger, purpose=purpose, config=config, steps=steps, artifacts=artifacts, tests=tests)
def P(key, label, type, default, help, **kw): return dict(key=key, label=label, type=type, default=default, help=help, **kw)
FLOWS = [
 F('create-relationship', 'Create New Relationship', 'CPO (UX) · PM (scope)', 'Initiator picks a template or presses Create Relationship',
   'From a template to a sent invite in under 3 minutes, with every field pre-filled from the template, the token registry and saved preferences.',
   [P('assistant_default', 'Open the Assistant by Default', 'boolean', True, 'Template page CTA opens the onboarding modal and assisted wizard.'),
    P('quick_fields', 'Fields Asked in the Modal', 'list', ['their_first', 'my_label', 'their_label', 'name'], 'Everything else is pre-filled.'),
    P('name_pattern', 'Default Relationship Name', 'token', '{{display.relationship_name}}', 'Token or pattern.'),
    P('aspect_range', 'Recommended Aspects', 'range', [4, 6], 'Best Practice Check bounds.'),
    P('autosave_seconds', 'Autosave Every (Seconds)', 'number', 2, 'Draft saves while typing.'),
    P('remember_settings', 'Remember Stage 2 Choices', 'boolean', True, 'Saves Mode, Tolerance and Reminders as user defaults.')],
   [S('t', 'trigger', 'Template Picked', ['m'], 'pub-template-page'), S('m', 'action', 'Onboarding Modal · 3 Quick Fields', ['signed'], 'onb-modal'),
    S('signed', 'decision', 'Signed In?', [('s1', 'yes'), ('acct', 'no')]), S('acct', 'action', 'Stage 4 Account (Sign Up or Sign In)', ['s1'], 'wiz-s4'),
    S('s1', 'action', 'Stage 1 Details (Pre-Filled)', ['s2'], 'onb-assist-s1'), S('s2', 'action', 'Stage 2 Settings (Defaults)', ['s3'], 'onb-assist-s2'),
    S('s3', 'action', 'Stage 3 Aspects + Best Practice Check', ['bp'], 'onb-assist-s3'), S('bp', 'decision', 'Check Passes?', [('s5', 'pass or tip'), ('s3', 'to fix')]),
    S('s5', 'action', 'Stage 5 Invite (Note, Preview)', ['send'], 'onb-assist-s5'), S('send', 'email', 'Send Invitation', ['st'], email='invitation'),
    S('st', 'state', 'State: Invite Sent', ['end'], 'rd-invited'), S('end', 'end', 'Hand Off to Invite and Join')],
   {'schema': ['schema/relationship-template.schema.json'], 'tokens': ['display.relationship_name', 'user.my_label', 'user.default_mode', 'user.default_tolerance', 'user.invite_note', 'copy.trial_starts'], 'emails': ['invitation'],
    'screens': ['pub-templates', 'pub-template-page', 'onb-modal', 'onb-assist-s1', 'onb-assist-s2', 'onb-assist-s3', 'onb-assist-s4', 'onb-assist-s5', 'rd-invited'], 'content': ['ONBOARDING-EVAL.md']},
   [{'given': 'A signed-in Initiator with saved label Brother', 'when': 'they open the modal from Brother–Sister', 'then': '"You Are Their" shows Brother and Stage 2 shows their saved Tolerance'},
    {'given': 'Stage 3 with 2 Aspects on', 'when': 'they press Continue', 'then': 'the check shows To Fix and Continue stays on Stage 3'},
    {'given': 'Stage 5', 'when': 'they press Send Invite', 'then': 'the Invitation email is sent and the trial has NOT started'}]),
 F('sign-up-and-verify', 'Sign Up and Verify', 'CPO', 'Visitor signs up without a template',
   'Create an account, confirm the email, land on a first-run checklist.',
   [P('verify_link_hours', 'Confirm Link Works For (Hours)', 'number', 24, ''), P('allow_unverified_setup', 'Allow Setup Before Confirming', 'boolean', True, 'Invites are held until the email is confirmed, then sent automatically (2.3.0 proposal, config/settings.json invite.auto_send_on_verify).'), P('news_default', 'Product News Default', 'boolean', False, 'Off by default (consent).')],
   [S('t', 'trigger', 'Sign Up Submitted', ['v'], 'auth-sign-up'), S('v', 'email', 'Send Confirm Email', ['w'], email='verify-email'), S('w', 'wait', 'Wait for Click (24 h)', [('ok', 'clicked'), ('re', 'not yet')], 'auth-verify'),
    S('re', 'action', 'Resend From Screen', ['w']), S('ok', 'state', 'Email Confirmed', ['wel'], 'auth-verified'), S('wel', 'email', 'Welcome Email', ['ob'], email='welcome'), S('ob', 'action', 'Member Onboarding Step 1', ['d'], 'onb-member'), S('d', 'end', 'First-Run Dashboard', screen='dash-i-first')],
   {'tokens': ['copy.sealed'], 'emails': ['verify-email', 'welcome'], 'screens': ['auth-sign-up', 'auth-verify', 'auth-verified', 'onb-member', 'dash-i-first']},
   [{'given': 'A new email', 'when': 'Sign Up is submitted', 'then': 'one Confirm email is sent and the screen says where it went'}]),
 F('sign-in-security', 'Sign In and Account Security', 'CPO · Engineering', 'Member signs in, asks for a link, or resets a password',
   'Password, magic link and reset paths that never reveal whether an email has an account.',
   [P('magic_link_minutes', 'Sign-In Link Works For (Minutes)', 'number', 15, ''), P('reset_link_minutes', 'Reset Link Works For (Minutes)', 'number', 60, ''), P('lockout_tries', 'Tries Before a Wait', 'number', 5, ''), P('lockout_minutes', 'Wait (Minutes)', 'number', 15, ''), P('session_days', 'Stay Signed In (Days)', 'number', 30, ''), P('new_device_alert', 'Alert on New Device', 'boolean', True, '')],
   [S('t', 'trigger', 'Sign In Screen', ['how'], 'auth-sign-in'), S('how', 'decision', 'Method', [('pw', 'password'), ('ml', 'email link'), ('fp', 'forgot')]),
    S('pw', 'decision', 'Password Matches?', [('dev', 'yes'), ('err', 'no')]), S('err', 'action', 'Neutral Error; Count Tries', ['t'], 'auth-sign-in-error'),
    S('ml', 'email', 'Send Sign-In Link + Code', ['dev'], 'auth-magic-link', 'magic-link'), S('fp', 'email', 'Send Reset Link (Same Answer Either Way)', ['rp'], 'auth-forgot-sent', 'password-reset'),
    S('rp', 'action', 'Choose New Password; Sign Out Others', ['pc'], 'auth-reset'), S('pc', 'email', 'Password Changed Email', ['t'], email='password-changed'),
    S('dev', 'decision', 'New Device?', [('al', 'yes'), ('in', 'no')]), S('al', 'email', 'New Sign-In Alert', ['in'], email='new-sign-in'), S('in', 'end', 'Signed In', screen='dash-i')],
   {'emails': ['magic-link', 'password-reset', 'password-changed', 'new-sign-in'], 'screens': ['auth-sign-in', 'auth-sign-in-error', 'auth-magic-link', 'auth-forgot', 'auth-forgot-sent', 'auth-reset', 'auth-reset-expired', 'auth-session-expired', 'set2-security']},
   [{'given': 'An unknown email', 'when': 'Forgot Password is submitted', 'then': 'the same "Check Your Email" screen shows and no email is sent'}]),
 F('counterparty-invite-and-join', 'Invite and Join', 'CPO · PM (expiry)', 'Invitation sent',
   'The Counterparty joins free in three steps; reminders are gentle; expiry is explained to both sides; billing is never mentioned to them.',
   [P('expiry_days', 'Invite Expires After (Days)', 'token', '{{invite.expiry_days}}', 'PM open.'), P('reminder_before_days', 'Reminder Before Expiry (Days)', 'number', 2, ''), P('reminders', 'Reminder Cadence', 'enum', 'standard', '', enum='enum.reminder_cadence')],
   [S('t', 'trigger', 'Invitation Email', ['open'], email='invitation'), S('open', 'decision', 'Opened Before Expiry?', [('j1', 'yes'), ('rem', 'not yet'), ('exp', 'expired')]),
    S('rem', 'email', 'Reminder (2 Days Before)', ['open'], email='invitation-reminder'), S('exp', 'action', 'Expired Screen; Tell the Initiator', ['exm'], 'err-invite-expired'), S('exm', 'email', 'Invite Expired (Initiator)', ['x'], email='invite-expired'),
    S('j1', 'action', 'Join Step 1 · Landing', ['dec'], 'join-s1'), S('dec', 'decision', 'Accept?', [('j2', 'accept'), ('dl', 'decline')]), S('dl', 'end', 'Declined (One Click)', screen='join-decline'),
    S('j2', 'action', 'Step 2 · Sign Up or Sign In', ['cs'], 'join-s2'), S('cs', 'action', 'Consent Screen', ['acc'], 'prv-consent'), S('acc', 'state', 'Accepted · Trial Starts (Initiator Only)', ['cj', 'cf']),
    S('cj', 'email', 'Counterparty Joined (to Initiator)', ['y'], email='counterparty-joined'), S('cf', 'action', 'Counterparty First Run', ['y'], 'dash-c-first'), S('y', 'end', 'Both Can Answer'), S('x', 'end', 'Back to Draft')],
   {'emails': ['invitation', 'invitation-reminder', 'invite-expired', 'counterparty-joined'], 'screens': ['join-s1', 'join-s2', 'join-s3', 'prv-consent', 'dash-c-first', 'err-invite-expired', 'err-invite-used'], 'tokens': ['invite.expiry_days', 'copy.sealed']},
   [{'given': 'A Counterparty', 'when': 'they read any email or screen in this flow', 'then': 'no price, trial, card or plan word appears'}]),
 F('trial-and-extra-week', 'Free Trial and Extra Week', 'PM (pricing) · CPO (copy)', 'Counterparty accepts',
   '7 free days start on accept; reminder 2 days before; no card means Stage 6 pauses with nothing lost; one free Extra Week.',
   [P('trial_days', 'Trial Days', 'token', '{{trial.days}}', 'PM locked.', locked=True), P('extra_days', 'Extra Week Days', 'token', '{{extra_week.days}}', 'PM locked.', locked=True), P('reminder_days', 'Reminder Before End (Days)', 'number', 2, '')],
   [S('t', 'trigger', 'Counterparty Accepted', ['tr']), S('tr', 'state', 'Free Trial (7 Days)', ['te'], 'bill-trial'), S('te', 'email', 'Trial Ending (2 Days Before)', ['card1'], email='trial-ending'),
    S('card1', 'decision', 'Card Added by Day 7?', [('paid', 'yes'), ('p1', 'no')]), S('p1', 'state', 'Stage 6 Paused', ['pe'], 'rd-trial-ended-i'), S('pe', 'email', 'Paused Emails (Both)', ['ew'], email='paused-initiator'),
    S('ew', 'decision', 'Take Extra Week?', [('xw', 'yes'), ('wait', 'no')]), S('xw', 'state', 'Extra Week (7 Days)', ['xe'], 'bill-extra', 'extra-week-started'), S('xe', 'email', 'Extra Week Ending', ['card2'], email='extra-week-ending'),
    S('card2', 'decision', 'Card Added?', [('paid', 'yes'), ('p2', 'no')]), S('p2', 'state', 'Paused After Extra Week', ['wait'], 'rd-paused-i'), S('wait', 'end', 'Paused · Add a Card Any Time'), S('paid', 'end', 'Card Added → Renewal Flow', screen='bill-card-added')],
   {'emails': ['trial-ending', 'paused-initiator', 'paused-counterparty', 'extra-week-started', 'extra-week-ending'], 'screens': ['bill-trial', 'bill-extra', 'rd-trial-ended-i', 'rd-trial-ended-c', 'rd-extra-week', 'rd-paused-i', 'rd-paused-c'], 'tokens': ['trial.days', 'extra_week.days', 'copy.nothing_lost']},
   [{'given': 'Invite sent but not accepted', 'when': '7 days pass', 'then': 'no trial has started and nothing pauses'}, {'given': 'Trial ended without a card', 'when': 'the Counterparty opens the relationship', 'then': 'they see Paused with no reason'}]),
 F('card-added-and-renewal', 'Card Added and Monthly Renewal', 'PM · CPO', 'Initiator saves a card',
   'Charge at the end of the free period, then monthly with a reminder 3 days before.',
   [P('renewal_reminder_days', 'Renewal Reminder (Days Before)', 'number', 3, ''), P('receipt_email', 'Send Receipts', 'boolean', True, '')],
   [S('t', 'trigger', 'Card Saved', ['c']), S('c', 'action', 'Charge When Free Period Ends', ['ok'], 'bill-card-added'), S('ok', 'decision', 'Charge OK?', [('r', 'yes'), ('d', 'no')]),
    S('r', 'email', 'Receipt', ['live'], email='receipt'), S('live', 'state', 'Live · Paid', ['rr'], 'rd-live-card'), S('rr', 'email', 'Renewal Reminder (3 Days)', ['c2'], 'bill-renewal', 'renewal-upcoming'),
    S('c2', 'action', 'Monthly Charge', ['ok']), S('d', 'end', 'Dunning Flow', screen='bill-failed')],
   {'emails': ['receipt', 'renewal-upcoming'], 'screens': ['bill-card-added', 'bill-renewal', 'rd-live-card']}, []),
 F('failed-payment-dunning', 'Failed Payment (Dunning)', 'PM (retry schedule) · CPO (copy)', 'A charge is declined',
   'Smart retries over 14 days (2.3.0 proposal, was days 2 and 5 with a day-7 pause); last notice on day 10; Stage 6 keeps running until day 14; nothing is deleted; the Counterparty is never told why.',
   [P('retry_mode', 'Retry Mode', 'enum', 'smart', 'Proposed in 2.3.0 (config/settings.json billing.dunning_mode). Stripe default: up to 8 tries within 2 weeks.'), P('final_notice_day', 'Last Notice On Day', 'number', 10, 'Proposed in 2.3.0.'), P('pause_day', 'Pause On Day', 'token', '{{billing.dunning_pause_day}}', 'Proposed in 2.3.0 (was 7).')],
   [S('t', 'trigger', 'Charge Declined (Day 0)', ['e1'], 'bill-failed'), S('e1', 'email', 'Payment Didn’t Go Through', ['r1'], email='payment-failed'), S('r1', 'wait', 'Smart Retries (Up to 8 in 14 Days)', ['k1']),
    S('k1', 'decision', 'Paid?', [('ok', 'yes'), ('r2', 'no')]), S('r2', 'wait', 'Day 10 Reached', ['k2']), S('k2', 'decision', 'Paid?', [('ok', 'yes'), ('e3', 'no')]),
    S('e3', 'email', 'Last Notice', ['k3'], 'bill-final', 'payment-final'), S('k3', 'decision', 'Card Updated by Day 14?', [('ok', 'yes'), ('pz', 'no')]),
    S('pz', 'state', 'Stage 6 Paused (Both Told, No Reason)', ['end'], email='paused-counterparty'), S('ok', 'end', 'Live Again', screen='bill-reactivated'), S('end', 'end', 'Paused · Update Card Any Time')],
   {'emails': ['payment-failed', 'payment-final', 'paused-initiator', 'paused-counterparty'], 'screens': ['bill-failed', 'bill-final'], 'tokens': ['billing.dunning_retry_days', 'billing.dunning_pause_day']}, []),
 F('cancel-and-win-back', 'Cancel, Win-Back and Reactivate', 'PM (offers) · CPO', 'Initiator presses Cancel Plan',
   'Cancel in two clicks, keep access to period end, one win-back email, restart in one click.',
   [P('reason_optional', 'Reason Is Optional', 'boolean', True, ''), P('winback_days', 'Win-Back Email After (Days)', 'number', 14, ''), P('winback_count', 'Win-Back Emails', 'number', 1, 'Only one.'), P('offer', 'Offer in Win-Back', 'enum', 'none', 'PM open: none, Extra Week, discount.')],
   [S('t', 'trigger', 'Cancel Plan', ['dlg'], 'bill-cancel'), S('dlg', 'decision', 'Confirm?', [('c', 'cancel'), ('k', 'keep')]), S('k', 'end', 'Kept', screen='bill-card-added'),
    S('c', 'email', 'Cancelled Email', ['run'], email='cancelled'), S('run', 'state', 'Runs to Period End', ['undo'], 'bill-cancelled'), S('undo', 'decision', 'Kept Before End?', [('k', 'yes'), ('pz', 'no')]),
    S('pz', 'state', 'Paused · Plan Ended', ['wb'], 'bill-winback'), S('wb', 'email', 'Win-Back (Day 14, Once)', ['re'], email='win-back'), S('re', 'decision', 'Restart?', [('ra', 'yes'), ('stay', 'no')]),
    S('ra', 'email', 'Restarted (+ Resumed Note to Counterparty)', ['live'], email='reactivated'), S('live', 'end', 'Live Again', screen='bill-reactivated'), S('stay', 'end', 'Stays Paused · Data Kept')],
   {'emails': ['cancelled', 'win-back', 'reactivated', 'resumed-counterparty'], 'screens': ['bill-cancel', 'bill-cancelled', 'bill-winback', 'bill-reactivated']}, []),
 F('data-export', 'Download Your Data', 'CPO · Engineering', 'Member presses Request Export',
   'A readable ZIP (JSON, CSV, guide) within minutes; link needs sign-in and expires.',
   [P('link_days', 'Link Works For (Days)', 'token', '{{retention.export_link_days}}', 'PM open.'), P('formats', 'Formats', 'list', ['json', 'csv'], '')],
   [S('t', 'trigger', 'Request Export', ['b'], 'set2-data'), S('b', 'action', 'Build ZIP (Answers, Results, Chat, Templates, Account)', ['e']), S('e', 'email', 'Export Ready', ['d'], email='export-ready'), S('d', 'end', 'Download (Signed In)', screen='set2-export-ready')],
   {'emails': ['export-ready'], 'screens': ['set2-data', 'set2-export-ready']}, []),
 F('account-deletion', 'Account Deletion With Grace Period', 'PM (retention) · CPO', 'Member confirms Delete Account',
   'Scheduled deletion with a grace period, a reminder, one-click cancel, and a closed-relationship note to the other person.',
   [P('grace_days', 'Grace Period (Days)', 'token', '{{retention.deletion_grace_days}}', 'PM open.'), P('reminder_days', 'Reminder Before (Days)', 'number', 3, ''), P('answers_after_close_days', 'Other Person Keeps Shared Answers (Days)', 'number', 30, 'PM open.')],
   [S('t', 'trigger', 'Delete Confirmed (Type DELETE)', ['s'], 'set2-delete'), S('s', 'email', 'Deletion Scheduled', ['g'], 'acct-deletion-scheduled', 'deletion-scheduled'), S('g', 'decision', 'Cancelled in Grace Period?', [('keep', 'yes'), ('rm', 'no')]),
    S('rm', 'email', 'Reminder 3 Days Before', ['run'], email='deletion-reminder'), S('run', 'action', 'Delete Account; Close Relationships', ['cp', 'fin']), S('cp', 'email', 'Relationship Closed (Other Person)', ['done'], email='relationship-closed-counterparty'),
    S('fin', 'email', 'Account Deleted', ['done'], email='account-deleted'), S('done', 'end', 'Deleted', screen='acct-deleted'), S('keep', 'end', 'Nothing Changed', screen='set2-data')],
   {'emails': ['deletion-scheduled', 'deletion-reminder', 'account-deleted', 'relationship-closed-counterparty'], 'screens': ['set2-delete', 'acct-deletion-scheduled', 'acct-deleted'], 'tokens': ['retention.deletion_grace_days']}, []),
]
SHAPE = {'trigger': ('#e2eee6', '#2d6549'), 'action': ('#ffffff', '#37474f'), 'decision': ('#fdf5d6', '#665624'), 'wait': ('#f2f8f9', '#276a80'), 'email': ('#deeef1', '#276a80'), 'state': ('#e8f6ec', '#2f6a4b'), 'end': ('#f7f9fa', '#4f5d6b')}
def layout(f):
    st = {s['id']: s for s in f['steps']}; rank = {f['steps'][0]['id']: 0}; order = [f['steps'][0]['id']]
    i = 0
    while i < len(order):
        s = st[order[i]]
        for n in s['next']:
            if n['to'] not in rank: rank[n['to']] = rank[s['id']] + 1; order.append(n['to'])
        i += 1
    for s in f['steps']:
        if s['id'] not in rank: rank[s['id']] = max(rank.values()) + 1; order.append(s['id'])
    # longest-path layering over forward edges (an edge back to an earlier BFS node is a loop, drawn on the right)
    back, seen, stack = set(), set(), set()
    def dfs(u):
        seen.add(u); stack.add(u)
        for n in st[u]['next']:
            v = n['to']
            if v in stack: back.add((u, v))
            elif v not in seen: dfs(v)
        stack.discard(u)
    for sid in order:
        if sid not in seen: dfs(sid)
    for _ in range(len(order)):
        for sid in order:
            for n in st[sid]['next']:
                if (sid, n['to']) not in back and rank[n['to']] < rank[sid] + 1: rank[n['to']] = rank[sid] + 1
    rows = {}
    for sid in order: rows.setdefault(rank[sid], []).append(sid)
    return st, rank, rows
def svg(f):
    st, rank, rows = layout(f)
    W, H, GX, GY = 210, 54, 26, 46
    PAD = 70
    cols = max(len(v) for v in rows.values()); inner = cols * (W + GX) + GX; width = inner + 2 * PAD; height = (max(rows) + 1) * (H + GY) + GY
    pos = {}
    for r, ids in rows.items():
        off = PAD + (inner - (len(ids) * (W + GX) - GX)) / 2
        for j, sid in enumerate(ids): pos[sid] = (off + j * (W + GX), GY / 2 + r * (H + GY))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" height="{height:.0f}" font-family="Inter,Arial,sans-serif" role="img" aria-label="{html.escape(f["name"])} flow">',
           f'<title>{html.escape(f["name"])}</title><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#4f5d6b"/></marker></defs><rect width="100%" height="100%" fill="#ffffff"/>']
    for s in f['steps']:
        x, y = pos[s['id']]
        for n in s['next']:
            if n['to'] not in pos: continue
            x2, y2 = pos[n['to']]; a = (x + W / 2, y + H); b = (x2 + W / 2, y2)
            if y2 == y:
                l, r2 = (x + W, x2) if x2 > x else (x, x2 + W)
                path = f'M{l:.0f} {y + H / 2:.0f} L{r2:.0f} {y2 + H / 2:.0f}'; lx, ly = (l + r2) / 2 - 10, y + H / 2 - 5
            elif abs(x2 - x) < 1 and y2 - y > H + GY + 1:
                path = f'M{x:.0f} {y + H / 2:.0f} C{x - 55:.0f} {y + H / 2:.0f} {x2 - 55:.0f} {y2 + H / 2:.0f} {x2:.0f} {y2 + H / 2:.0f}'; lx, ly = x - 62, (y + y2) / 2 + H / 2
            elif y2 < y:
                path = f'M{x + W:.0f} {y + H / 2:.0f} C{x + W + 40:.0f} {y + H / 2:.0f} {x2 + W + 40:.0f} {y2 + H / 2:.0f} {x2 + W:.0f} {y2 + H / 2:.0f}'; lx, ly = x + W + 8, (y + y2) / 2 + H / 2
            else:
                my = (a[1] + b[1]) / 2; path = f'M{a[0]:.0f} {a[1]:.0f} C{a[0]:.0f} {my:.0f} {b[0]:.0f} {my:.0f} {b[0]:.0f} {b[1]:.0f}'; lx, ly = (a[0] + b[0]) / 2 + 4, my - 2
            out.append(f'<path d="{path}" fill="none" stroke="#4f5d6b" stroke-width="1.4" marker-end="url(#a)"/>')
            if n.get('when'): out.append(f'<text x="{lx:.0f}" y="{ly:.0f}" font-size="11" fill="#276a80" font-weight="600">{html.escape(n["when"])}</text>')
    for s in f['steps']:
        x, y = pos[s['id']]; fill, ink = SHAPE[s['type']]
        rx = 27 if s['type'] in ('trigger', 'end') else (2 if s['type'] == 'decision' else 8)
        dash = ' stroke-dasharray="5 3"' if s['type'] == 'wait' else ''
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{W}" height="{H}" rx="{rx}" fill="{fill}" stroke="{ink}" stroke-width="{2 if s["type"] == "decision" else 1.3}"{dash}/>')
        tag = {'trigger': '▶ Trigger', 'action': '■ Step', 'decision': '◆ Decision', 'wait': '◷ Wait', 'email': '✉ Email', 'state': '● State', 'end': '■ End'}[s['type']]
        out.append(f'<text x="{x + 10:.0f}" y="{y + 17:.0f}" font-size="10" fill="{ink}" font-weight="700">{tag}{" · " + html.escape(s.get("screen") or s.get("email") or "") if (s.get("screen") or s.get("email")) else ""}</text>')
        words, lines, cur = s['label'].split(), [], ''
        for w in words:
            if len(cur + ' ' + w) > 30: lines.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        lines.append(cur)
        for k, ln in enumerate(lines[:2]): out.append(f'<text x="{x + 10:.0f}" y="{y + 33 + k * 14:.0f}" font-size="12.5" fill="#363d49" font-weight="600">{html.escape(ln)}</text>')
    out.append('</svg>')
    return '\n'.join(out)
def mmd(f):
    sh = {'trigger': ('([', '])'), 'action': ('[', ']'), 'decision': ('{', '}'), 'wait': ('[/', '/]'), 'email': ('>', ']'), 'state': ('[(', ')]'), 'end': ('([', '])')}
    L = [f'%% {f["name"]} · v{f["version"]} · generated from flows/{f["id"]}.json', 'flowchart TD']
    for s in f['steps']:
        a, b = sh[s['type']]; L.append(f'  {s["id"]}{a}"{s["label"].replace(chr(34), "")}"{b}')
    for s in f['steps']:
        for n in s['next']: L.append(f'  {s["id"]} -->' + (f'|{n["when"]}|' if n.get('when') else '') + f' {n["to"]}')
    return '\n'.join(L) + '\n'
SCHEMA = {'$schema': 'https://json-schema.org/draft/2020-12/schema', '$id': 'flows/flow.schema.json', 'title': 'Flow Routine (SOP)', 'type': 'object',
  'required': ['id', 'name', 'version', 'status', 'owner', 'trigger', 'config', 'steps', 'artifacts'],
  'properties': {'id': {'type': 'string'}, 'name': {'type': 'string'}, 'version': {'type': 'string'}, 'status': {'enum': ['draft', 'in-review', 'approved', 'changes-requested']}, 'owner': {'type': 'string'}, 'trigger': {'type': 'string'}, 'purpose': {'type': 'string'},
   'config': {'type': 'array', 'items': {'type': 'object', 'required': ['key', 'label', 'type', 'default'], 'properties': {'type': {'enum': ['boolean', 'number', 'list', 'range', 'token', 'enum']}, 'locked': {'type': 'boolean'}}}},
   'steps': {'type': 'array', 'items': {'type': 'object', 'required': ['id', 'type', 'label', 'next'], 'properties': {'type': {'enum': list(SHAPE)}, 'screen': {'description': 'Review id in config/screens.json'}, 'email': {'description': 'Id in emails/emails.json'},
     'next': {'type': 'array', 'items': {'type': 'object', 'required': ['to'], 'properties': {'to': {'type': 'string'}, 'when': {'type': 'string'}}}}}}},
   'artifacts': {'type': 'object', 'description': 'Grouped package: schema, tokens, emails, screens, content.'}, 'tests': {'type': 'array', 'items': {'required': ['given', 'when', 'then']}}}}
def write(out):
    os.makedirs(out + '/flows/diagrams', exist_ok=True)
    for f in FLOWS:
        ids = {s['id'] for s in f['steps']}
        for s in f['steps']:
            for n in s['next']: assert n['to'] in ids, (f['id'], n)
        json.dump(f, open(f'{out}/flows/{f["id"]}.json', 'w'), ensure_ascii=False, indent=1)
        open(f'{out}/flows/diagrams/{f["id"]}.svg', 'w').write(svg(f)); open(f'{out}/flows/diagrams/{f["id"]}.mmd', 'w').write(mmd(f))
    json.dump({'version': '2.2.0', 'flows': [{'id': f['id'], 'name': f['name'], 'status': f['status'], 'owner': f['owner']} for f in FLOWS]}, open(out + '/flows/index.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(SCHEMA, open(out + '/flows/flow.schema.json', 'w'), ensure_ascii=False, indent=1)
    return FLOWS
