"""Item #1 (docs folding): config/docs-map.json (reviewer-only build docs, both directions) and config/help.json (end-user in-context help only)."""
import json, os, re, glob
DOCS = 'https://as2designui.vercel.app'
TITLES = {}
def d(path, title, kind):
    TITLES[path] = (title, kind); return path
G = lambda p, t: d('/guides/' + p + '.html', t, 'Guide')
R = lambda p, t: d('/reference/' + p + '.html', t, 'Reference')
ST = lambda p, t: d('/start/' + p + '.html', t, 'Get Started')
PLANS = ST('plans-and-trial', 'Plans and Trial'); WHAT = ST('what-is-alignsynch', 'What Is AlignSynch'); CORE = ST('core-concepts', 'Core Concepts'); QUICK = ST('quickstart', 'Quickstart')
FREE = G('initiator/your-7-days-free', 'Your 7 Days Free'); CARD = G('initiator/add-a-card-or-take-your-extra-week', 'Add a Card or Take Your Extra Week'); PAY = G('initiator/payment', 'Payment')
PICK = G('initiator/pick-a-template', 'Pick a Template'); MYT = G('initiator/my-templates', 'My Templates'); SETUP = G('initiator/set-up-details-settings-and-aspects', 'Set Up Details, Settings and Aspects')
ACCT = G('initiator/create-your-account', 'Create Your Account'); SEND = G('initiator/send-the-invite', 'Send the Invite'); EDIT = G('initiator/edit-a-draft-or-sent-invite', 'Edit a Draft or Sent Invite')
COPY = G('initiator/copy-resend-or-cancel-an-invite', 'Copy, Resend or Cancel an Invite'); FAIL = G('initiator/if-a-draft-cant-be-created', 'If a Draft Can’t Be Created'); MYREL = G('initiator/my-relationships-and-start', 'My Relationships and Start')
PAUSE_I = G('initiator/when-a-relationship-pauses', 'When a Relationship Pauses (Initiator)'); PAUSE_C = G('counterparty/when-a-relationship-pauses', 'When a Relationship Pauses (Counterparty)')
ACCEPT = G('counterparty/accept-or-decline-an-invite', 'Accept or Decline an Invite'); REMOVE = G('counterparty/ask-to-be-removed', 'Ask to Be Removed'); SAVE_C = G('counterparty/save-these-aspects-as-a-template', 'Save These Aspects as a Template')
ANSWER = G('shared/answer-the-assessment', 'Answer the Assessment'); CHAT = G('shared/chat-and-discussion', 'Chat and Discussion'); LEAVE = G('shared/leave-a-relationship', 'Leave a Relationship')
PROPOSE = G('shared/propose-a-change', 'Propose a Change'); RESULTS = G('shared/results-and-align', 'Results and Align')
MENU = G('account/account-menu', 'Account Menu'); DEL = G('account/delete-your-account', 'Delete Your Account'); PROFILE = G('account/profile-and-password', 'Profile and Password')
CRUD = G('admin/crud-and-permissions', 'CRUD and Permissions'); ETPL = G('admin/email-templates', 'Email Templates'); RAIL = G('admin/who-sees-the-admin-rail', 'Who Sees the Admin Rail')
STAGE = {n: R(f'stages/stage-{n}-{s}', f'Stage {n} · {s.title()}') for n, s in [(1, 'details'), (2, 'settings'), (3, 'aspects'), (4, 'account'), (5, 'invite'), (6, 'align')]}
SCALE = R('states/answer-scale', 'Answer Scale'); STATES = R('states/relationship-states-by-role', 'Relationship States by Role'); CHIPS = R('states/status-chips', 'Status Chips')
COPYR = R('copy/copy-rules', 'Copy Rules'); GLOSS = R('copy/glossary', 'Glossary'); LOG = R('changelog', 'Docs Changelog')
EMAIL_REF = {'invitation': R('emails/invitation', 'Email · Invitation'), 'counterparty-joined': R('emails/counterparty-joined', 'Email · Counterparty Joined'),
             'paused-counterparty': R('emails/paused-counterparty', 'Email · Paused (Counterparty)'), 'paused-initiator': R('emails/paused-initiator', 'Email · Paused (Initiator)'), 'trial-ending': R('emails/trial-started', 'Email · Trial Started')}
RULES = [  # (regex on id, docs)
 (r'^pub-(pricing|pricing-wire)$|^wiz-s5-plan$', [PLANS, FREE]), (r'^pub-templates|^pub-template-page|^tpl-(library|work|in-app)$|^onb-modal$|^tpl-not-found', [PICK]),
 (r'^pub-(home|how-it-works|features|about)$|^pub-trust$|^touch-og$', [WHAT, CORE]), (r'^pub-(contact|blog|blog-post|terms|privacy)$', [WHAT]),
 (r'^tpl-(mine|mt-detail|proposal)|^tb-', [MYT]), (r'^wiz-s1$|^onb-assist-s1$|^wiz-from-mt$', [SETUP, STAGE[1]]), (r'^wiz-s2$|^onb-assist-s2$', [SETUP, STAGE[2]]),
 (r'^wiz-s3$|^onb-assist-s3$', [SETUP, STAGE[3]]), (r'^wiz-s4$|^onb-assist-s4$|^auth-(sign-up|verify|verified)$|^onb-member$', [ACCT, STAGE[4]]), (r'^wiz-s5$|^onb-assist-s5$', [SEND, STAGE[5], PLANS]),
 (r'^wiz-edit-invited$', [EDIT]), (r'^wiz-create-failed$', [FAIL]), (r'^rd-(draft|invite-cancelled)', [EDIT, STATES]), (r'^rd-invited', [COPY, STATES]),
 (r'^join-|^prv-consent$|^err-invite-', [ACCEPT]), (r'^app-(start|myrel)|^dash-i', [MYREL, QUICK]), (r'^dash-c', [CORE, ACCEPT]), (r'^dash-admin$', [MYREL, LEAVE]),
 (r'^rd-joined|^rd-waiting', [STATES, ANSWER]), (r'^rd-live-(i|c)$', [RESULTS, STAGE[6]]), (r'^rd-live-aspects', [PROPOSE]), (r'^rd-live-members-i$', [STATES]), (r'^rd-live-members-c$', [LEAVE, REMOVE]),
 (r'^rd-trial-payment$|^rd-invited-payment$', [FREE, PAY]), (r'^rd-(trial-ended|paused)-i|^rd-extra-week$|^as-(paused|lapsed)$|^as-locked$', [PAUSE_I, CARD]), (r'^rd-(trial-ended|paused)-c$|^as-(paused|lapsed)-c$', [PAUSE_C]),
 (r'^as-answer', [ANSWER, SCALE]), (r'^align$', [RESULTS, STAGE[6], SCALE]), (r'^chat-', [CHAT]), (r'^pay-billing$|^bill-|^rd-live-card$', [PAY, PLANS]), (r'^pay-c$', [CORE]),
 (r'^set-account$|^set2-(profile|security|notifications|privacy|prefs)', [PROFILE, MENU]), (r'^set2-(data|export-ready)', [PROFILE]), (r'^set2-delete|^acct-', [DEL]),
 (r'^prv-(center|sealed)', [CORE]), (r'^notif', [MENU]), (r'^sup-', [QUICK]), (r'^auth-', [PROFILE]), (r'^err-(404|500|offline)$', [COPYR]),
 (r'^adm-crud', [CRUD]), (r'^adm-spec', [RAIL]), (r'^ds-', [CHIPS, COPYR, GLOSS]), (r'^em-', [ETPL]), (r'^st-', [LOG]),
]
# ---------- end-user help (never build docs; Counterparty help never mentions billing) ----------
def H(title, tips, links=()):
    return {'title': title, 'tips': tips, 'links': [{'label': l, 'href': h} for l, h in links]}
HELP_RULES = [
 (r'^dash-i', H('Your Home', ['Next Steps lists the one thing to do in each relationship.', 'Your answers stay sealed until the other person finishes too.', 'Only you see your plan. The person you invite is never charged.'], [('Who Can See My Answers?', 'help-article.html')])),
 (r'^dash-c', H('Your Home', ['Answer at your own pace. Answers save as you go.', 'Nothing you answer is shown until you both finish.', 'You can leave a relationship any time from its Members tab.'], [('Who Can See My Answers?', 'help-article-c.html')])),
 (r'^dash-admin$', H('Owner Tools', ['Rename, pause or set reminders for this relationship.', 'Pausing keeps every answer. Nothing is deleted.'])),
 (r'^notif', H('Notifications', ['Choose instant emails or a digest in Settings › Notifications.', 'Security notices are always on.'])),
 (r'^as-locked$', H('Why Is Answering Paused?', ['Answering pauses when Stage 6 is paused. Your answers are kept.', 'It resumes as soon as the relationship is active again.'])),
 (r'^set2-.*-c$|^acct-deletion-scheduled-c$', H('Settings', ['Your settings only change things for you.', 'Download or delete your data any time from Your Data.'], [('Privacy Center', 'privacy-center-c.html')])),
 (r'^set2-|^acct-deletion-scheduled$', H('Settings', ['Your settings only change things for you, not the other person.', 'Download or delete your data any time from Your Data.'], [('Privacy Center', 'privacy-center.html')])),
 (r'^prv-.*-c$', H('Privacy', ['Answers stay sealed until you both finish.', 'Nobody outside a relationship can see it exists.'], [('Who Can See My Answers?', 'help-article-c.html')])),
 (r'^prv-', H('Privacy', ['Answers stay sealed until you both finish.', 'Nobody outside a relationship can see it exists.'], [('Who Can See My Answers?', 'help-article.html')])),
 (r'^bill-failed$|^bill-final$', H('Payment Didn’t Go Through', ['We keep trying over the next 2 weeks. Stage 6 keeps running meanwhile.', 'Update your card any time. Nothing is ever deleted.', 'The person you invited is never told why.'])),
 (r'^bill-c-guard$', H('Help', ['This page isn’t part of your account.', 'Your relationships are on your Home page.'])),
 (r'^bill-|^rd-live-card$', H('Payment', ['Basic is $9.99 a month for one relationship.', 'The 7 free days start when the other person accepts.', 'Only you see this. The person you invite is never charged.'])),
 (r'^tb-', H('Template Builder', ['Start from a preset or a blank template.', 'Each Aspect needs a title and one question.', 'Saved templates appear in My Templates.'])),
 (r'^tpl-not-found$', H('Template Not Found', ['The template may have been archived or the link mistyped.', 'Browse the Library to pick another.'])),
 (r'^sup-.*-c$', H('Help and Support', ['Search the articles, or write to us. A person replies within one working day.'])),
 (r'^sup-', H('Help and Support', ['Search the articles, or write to us. A person replies within one working day.', 'Support never opens your relationship or your answers.'])),
]
DEFAULT_HELP = {'initiator': H('Help for This Page', ['Your answers stay sealed until the other person finishes.', 'Only you see your plan and payment.']),
                'counterparty': H('Help for This Page', ['Your answers stay sealed until you both finish.', 'You can leave a relationship any time.'])}

def build(out, settings):
    S = json.load(open(out + '/config/screens.json'))['screens']
    flows = {}
    for f in glob.glob(out + '/flows/*.json'):
        if f.endswith('schema.json'): continue
        try: x = json.load(open(f))
        except Exception: continue
        if 'id' not in x: continue
        scr = set((x.get('artifacts') or {}).get('screens', [])) | {st.get('screen') for st in x.get('steps', []) if st.get('screen')}
        em = set((x.get('artifacts') or {}).get('emails', [])) | {st.get('email') for st in x.get('steps', []) if st.get('email')}
        flows[x['id']] = (x.get('name', x['id']), scr, em)
    by_setting = {}
    for st in settings:
        for sid in st.get('screens', []): by_setting.setdefault(sid, []).append(st['key'])
    screens = {}; docs = {}
    for s in S:
        sid = s['id']; g = []
        for rx, ds in RULES:
            if re.search(rx, sid): g = ds; break
        fl = sorted(k for k, (n, sc, em) in flows.items() if sid in sc or (sid.startswith('em-') and sid[3:] in em))
        ems = sorted({e for k in fl for e in flows[k][2]} if not sid.startswith('em-') else set())
        if sid.startswith('em-') and sid[3:] in EMAIL_REF: g = g + [EMAIL_REF[sid[3:]]]
        keys = sorted(set(by_setting.get(sid, [])))
        decisions = sorted({x['decision_ref'] for x in settings if x['key'] in keys and x.get('decision_ref')})
        screens[sid] = {'spec': s.get('src') or s['path'], 'docs': [{'title': TITLES[p][0], 'kind': TITLES[p][1], 'url': DOCS + p} for p in g], 'flows': fl, 'emails': ems[:8], 'settings': keys, 'decisions': decisions}
        for p in g: docs.setdefault(DOCS + p, {'title': TITLES[p][0], 'kind': TITLES[p][1], 'screens': []})['screens'].append(sid)
        for k in fl: docs.setdefault('studio/flow.html?id=' + k, {'title': 'Flow · ' + flows[k][0], 'kind': 'Flow', 'screens': []})['screens'].append(sid)
    for p, (t, k) in TITLES.items():
        docs.setdefault(DOCS + p, {'title': t, 'kind': k, 'screens': []})
    gaps = [s['id'] for s in S if not re.match(r'^(st-|adm-|ds-|em-|crud|admin)', s['id']) and not any(x['kind'] in ('Guide', 'Get Started') for x in screens[s['id']]['docs'])]  # member screens with no user guide yet
    dm = {'version': '2.3.0', 'audience': 'reviewers only (build docs). Product screens never load this file; they load config/help.json.',
          'docs_site': DOCS, 'rule': 'Every screen links to its spec and docs here; every doc links back to its screens (Studio › Docs). Approved changes open doc follow-ups (see config/release-gate.json).',
          'screens': screens, 'docs': dict(sorted(docs.items(), key=lambda kv: (kv[1]['kind'], kv[1]['title']))), 'gaps_no_doc': gaps}
    json.dump(dm, open(out + '/config/docs-map.json', 'w'), ensure_ascii=False, indent=1)
    help_ = {'version': '2.3.0', 'audience': 'members (end-user help only). No build docs, no spec links. Counterparty entries never mention billing.', 'default_help': DEFAULT_HELP, 'screens': {}}
    for s in S:
        for rx, h in HELP_RULES:
            if re.search(rx, s['id']): help_['screens'][s['id']] = {'help': h}; break
    json.dump(help_, open(out + '/config/help.json', 'w'), ensure_ascii=False, indent=1)
    return dict(screens=len(screens), docs=len(docs), gaps=len(gaps), help=len(help_['screens']))
