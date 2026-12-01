# Screen registry for the unified mockup. id = stable review id. path relative to the unified root.
# src = canonical source file (relative to ~/local/alignsynch/project-spec). fid = fidelity: hifi | wire | ref
# fam = state-switcher family. audit = state name in launch-desk/2026-11-29-design-coverage-audit.csv
P='spec-design-v2-prototype/'
B13='spec-design-v2-bundles/13-admin-project-spec/'
W='spec-website-v2/'
G=[]
def g(group, rows): G.append((group, rows))
def s(id,title,path,src,fid='hifi',fam=None,audit='',role=None,state=None,empty=None,note=''):
    return dict(id=id,title=title,path=path,src=src,fid=fid,fam=fam,audit=audit,role=role,state=state,empty=empty,note=note)

g('Public Website', [
 s('pub-home','Home','site/01-home/index.html',W+'01-home/index.html',audit=''),
 s('pub-features','Features (Wireframe)','site/02-features/wireframe.html',W+'02-features/wireframe.html','wire'),
 s('pub-how-it-works','How It Works (Home Section)','site/01-home/index.html#how-it-works',W+'01-home/index.html'),
 s('pub-pricing','Pricing · One Plan (Basic)','app/pricing.html',P+'pricing.html',audit='pricing',note='Patched from 3 plans to Basic only (PM decision 2026-11-19, PR #1241).'),
 s('pub-pricing-wire','Pricing (Wireframe, Copy Source)','site/03-pricing/wireframe.html',W+'03-pricing/wireframe.html','wire'),
 s('pub-templates','Relationship Templates (Public Catalog)','app/relationship-templates.html',P+'relationship-templates.html',audit='relationship-templates (public catalog)'),
 s('pub-templates-from-pricing','Catalog · Step 1 of 2 (From Pricing)','app/relationship-templates.html?from=pricing&plan=basic#catalog',P+'relationship-templates.html',audit='relationship-templates-from-pricing (Step 1 of 2)'),
 s('pub-template-page','Public Template Page (Brother–Sister)','app/relationship-template-public.html',P+'relationship-template-public.html',audit='relationship-template-public'),
 s('pub-about','About (Wireframe)','site/04-about/wireframe.html',W+'04-about/wireframe.html','wire'),
 s('pub-contact','Contact and Support (Wireframe)','site/05-contact-support/wireframe.html',W+'05-contact-support/wireframe.html','wire'),
 s('pub-blog','Blog (Wireframe)','site/06-blog/wireframe.html',W+'06-blog/wireframe.html','wire'),
 s('pub-blog-post','Blog Post (Wireframe)','site/06-blog/wireframe-post.html',W+'06-blog/wireframe-post.html','wire'),
 s('pub-terms','Terms (Wireframe)','site/07-legal/wireframe.html',W+'07-legal/wireframe.html','wire'),
 s('pub-privacy','Privacy (Wireframe)','site/07-legal/wireframe-privacy.html',W+'07-legal/wireframe-privacy.html','wire'),
])
g('Sign-Up and Create Wizard', [
 s('wiz-s1','Stage 1 · Details','app/wizard.html?stage=1',P+'wizard.html',fam='wizard',audit='wizard (Stage 1 Details)',state='1'),
 s('wiz-s2','Stage 2 · Settings','app/wizard.html?stage=2',P+'wizard.html',fam='wizard',audit='wizard-stage2 (Settings)',state='2'),
 s('wiz-s3','Stage 3 · Aspects (Drawer)','app/wizard.html?stage=3',P+'wizard.html',fam='wizard',audit='wizard-stage3 (Aspects)',state='3'),
 s('wiz-s4','Stage 4 · Account (Sign Up or Sign In)','app/wizard.html?stage=4',P+'wizard.html',fam='wizard',audit='wizard-stage4 (Account)',state='4'),
 s('wiz-s5','Stage 5 · Invite','app/wizard.html?stage=5',P+'wizard.html',fam='wizard',audit='wizard-stage5 (Invite)',state='5'),
 s('wiz-s5-plan','Stage 5 · Plan From Pricing','app/wizard.html?stage=5&from=pricing&plan=basic',P+'wizard.html',audit='wizard-stage5-plan (plan from Pricing)'),
 s('wiz-from-mt','From a My Template','app/wizard.html?stage=1&from=my-template',P+'wizard.html',audit='wizard-from-my-template'),
 s('wiz-edit-invited','Edit After Invite (Stages 1–3)','app/wizard.html?stage=3&edit=invited',P+'wizard.html',audit='wizard-edit-invited'),
 s('wiz-create-failed','Couldn\u2019t Create This Draft','app/create-failed.html',P+'create-failed.html',audit='create-failed (Couldn\'t Create This Draft)'),
])
g('Counterparty Join', [
 s('join-s1','Step 1 · Invite Landing','app/counterparty-join.html?step=1',P+'counterparty-join.html',fam='join',audit='join-step1',role='counterparty',state='1'),
 s('join-s2','Step 2 · Sign Up or Sign In','app/counterparty-join.html?step=2',P+'counterparty-join.html',fam='join',audit='join-step2',role='counterparty',state='2'),
 s('join-s3','Step 3 · Accept','app/counterparty-join.html?step=3',P+'counterparty-join.html',fam='join',audit='join-step3',role='counterparty',state='3'),
 s('join-decline','Decline (One Click, Optional Reason)','app/counterparty-join.html?step=1#decline',P+'counterparty-join.html',audit='join-declined',role='counterparty'),
 s('join-landed','Lands on Relationship (You\u2019ve Joined)','app/relationship-detail.html?role=counterparty&from=join',P+'relationship-detail.html',audit='rd-joined-landing-counterparty',role='counterparty',state='joined'),
])
g('Start and My Relationships', [
 s('app-start','Start','app/start.html',P+'start.html',audit='start'),
 s('app-myrel','My Relationships','app/my-relationships.html',P+'my-relationships.html',fam='myrel',audit='my-relationships',empty='0'),
 s('app-myrel-empty','My Relationships · Empty','app/my-relationships.html?empty=1',P+'my-relationships.html',fam='myrel',audit='my-relationships-empty',empty='1'),
])
g('Templates', [
 s('tpl-library','Templates · Library','app/templates.html?tab=library',P+'templates.html',fam='tpl',audit='templates (Library)',state='library',empty='0'),
 s('tpl-mine','Templates · My Templates','app/templates.html?tab=mine',P+'templates.html',fam='tpl',audit='templates-mine',state='mine',empty='0'),
 s('tpl-mine-empty','My Templates · Empty','app/templates.html?tab=mine&empty=1',P+'templates.html',fam='tpl',audit='templates-mine-empty',state='mine',empty='1'),
 s('tpl-work','Library · Work Filter','app/templates.html?tab=library&filter=work',P+'templates.html',audit='templates-work'),
 s('tpl-in-app','In-App Template Page (Brother–Sister)','app/relationship-template.html',P+'relationship-template.html',audit='relationship-template (in-app)'),
 s('tpl-mt-detail','My Template Detail · In Use (Archive Only)','app/my-template-detail.html',P+'my-template-detail.html',audit='my-template-detail'),
 s('tpl-mt-detail-unused','My Template Detail · Unused (Can Delete)','app/my-template-detail.html?id=ev',P+'my-template-detail.html',audit='my-template-detail-unused'),
 s('tpl-proposal','Propose to Library','app/template-proposal.html',P+'template-proposal.html',audit='template-proposal'),
])
RD='app/relationship-detail.html'
def rd(id,title,q,audit,role='initiator',state=None,note=''):
    return s(id,title,RD+q,P+'relationship-detail.html',fam='rd',audit=audit,role=role,state=state,note=note)
g('Relationship Detail', [
 rd('rd-draft','Draft','?state=draft&role=initiator','rd-draft',state='draft'),
 rd('rd-draft-members','Draft · Members','?state=draft&role=initiator#members','rd-draft-members',state='draft'),
 rd('rd-draft-saved','Saved as Draft (From Wizard)','?from=wizard&draft=1','rd-draft',state='draft'),
 rd('rd-invite-cancelled','Invite Cancelled · Back to Draft','?state=draft&notice=invite-cancelled','',state='draft'),
 rd('rd-invited','Invite Sent','?state=invited&role=initiator','rd-invite-sent',state='invited'),
 rd('rd-invited-members','Invite Sent · Members (Copy, Resend, Cancel)','?state=invited&role=initiator#members','rd-invite-sent',state='invited'),
 rd('rd-invited-aspects','Invite Sent · Aspects','?state=invited&role=initiator#aspects','rd-invite-sent-aspects',state='invited'),
 rd('rd-invited-payment','Invite Sent · Payment (Trial Starts When They Accept)','?state=invited&role=initiator#payment','',state='invited'),
 rd('rd-joined-i','Joined · Initiator','?state=joined&role=initiator','rd-joined-initiator',state='joined'),
 rd('rd-joined-c','Joined · Counterparty','?state=joined&role=counterparty','rd-joined-landing-counterparty',role='counterparty',state='joined'),
 rd('rd-waiting-i','Waiting on Elena · Initiator','?state=waiting&role=initiator','rd-waiting-initiator',state='waiting'),
 rd('rd-waiting-c','Waiting · Counterparty','?state=waiting&role=counterparty','rd-waiting-counterparty',role='counterparty',state='waiting'),
 rd('rd-live-i','Live (Trial Running) · Results In','?state=live&role=initiator','rd-live',state='live'),
 rd('rd-live-c','Live · Counterparty','?state=live&role=counterparty','',role='counterparty',state='live'),
 rd('rd-live-aspects-i','Live · Aspects · Propose a Change','?state=live&role=initiator#aspects','rd-live-aspects',state='live'),
 rd('rd-live-aspects-c','Live · Aspects · Accept or Decline','?state=live&role=counterparty#aspects','rd-live-aspects-counterparty',role='counterparty',state='live'),
 rd('rd-live-members-i','Live · Members','?state=live&role=initiator#members','rd-live-members',state='live'),
 rd('rd-live-members-c','Live · Members · Leave (Counterparty)','?state=live&role=counterparty#members','rd-live-members-counterparty',role='counterparty',state='live'),
 rd('rd-trial-payment','Trial · Payment Tab (Days Left)','?state=live&role=initiator#payment','rd-live-payment (trial running)',state='trial'),
 rd('rd-trial-ended-i','Trial Ended · Paused (Initiator)','?state=trial-ended&role=initiator','rd-trial-ended-initiator',state='trial-ended'),
 rd('rd-trial-ended-i-pay','Trial Ended · Payment Tab','?state=trial-ended&role=initiator#payment','rd-trial-ended-initiator-payment',state='trial-ended'),
 rd('rd-trial-ended-c','Trial Ended · Counterparty (No Billing)','?state=trial-ended&role=counterparty','rd-trial-ended-counterparty',role='counterparty',state='trial-ended'),
 rd('rd-extra-week','Extra Week Running','?state=live&role=initiator&ext=1&from=extend','rd-extended-live (Extra Week running)',state='extra-week'),
 rd('rd-paused-i','Paused After Extra Week · Initiator','?state=trial-ended-extended&role=initiator','rd-trial-ended-extended-initiator',state='paused'),
 rd('rd-paused-i-pay','Paused After Extra Week · Payment Tab','?state=trial-ended-extended&role=initiator#payment','rd-trial-ended-extended-initiator-payment',state='paused'),
 rd('rd-paused-c','Paused After Extra Week · Counterparty','?state=trial-ended-extended&role=counterparty','rd-trial-ended-extended-counterparty',role='counterparty',state='paused'),
])
g('Assessment and Align', [
 s('as-answer','Assessment · Answer (Initiator)','app/assessment.html',P+'assessment.html',fam='as',audit='assessment (answer)',role='initiator',state='live'),
 s('as-answer-c','Assessment · Answer (Counterparty)','app/assessment.html?role=counterparty',P+'assessment.html',fam='as',audit='assessment-counterparty',role='counterparty',state='live'),
 s('as-paused','Assessment · Answering Is Paused','app/assessment.html?state=paused',P+'assessment.html',fam='as',audit='',role='initiator',state='paused'),
 s('as-paused-c','Assessment · Paused (Counterparty)','app/assessment.html?state=paused&role=counterparty',P+'assessment.html',fam='as',role='counterparty',state='paused'),
 s('as-lapsed','Assessment · Still Paused (Lapsed)','app/assessment.html?state=lapsed',P+'assessment.html',fam='as',role='initiator',state='trial-ended'),
 s('as-lapsed-c','Assessment · Lapsed (Counterparty)','app/assessment.html?state=lapsed&role=counterparty',P+'assessment.html',fam='as',role='counterparty',state='trial-ended'),
 s('align','Stage 6: Align','app/align.html',P+'align.html',audit='align (Stage 6)'),
])
g('Chat', [
 s('chat-all','Chat · All Conversations','app/chat.html',P+'chat.html',audit='chat'),
 s('chat-rel','Chat · One Relationship','app/chat.html?relationship=busy',P+'chat.html',audit='chat-relationship'),
 s('chat-rel-invited','Chat · Waiting to Join','app/chat.html?relationship=dad70',P+'chat.html',audit='chat-relationship-invited',note='Which ?relationship= value maps to invited vs paused is read from DESIGN-NOTES / PROGRESS; verify on screen.'),
 s('chat-rel-paused','Chat · Paused (Read-Only)','app/chat.html?relationship=cofound',P+'chat.html',audit='chat-relationship-paused'),
])
g('Account, Payment and Settings', [
 s('pay-billing','Payment · Billing (Initiator)','app/payment.html',P+'payment.html',fam='pay',audit='payment',role='initiator'),
 s('pay-c','Payment · Counterparty View (No Billing)','app/payment.html?role=counterparty',P+'payment.html',fam='pay',audit='payment-counterparty',role='counterparty'),
 s('set-account','Account Settings','app/settings.html',P+'settings.html',audit='settings'),
])
g('Admin', [
 s('adm-crud','CRUD and Permissions Matrix','app/admin-crud-matrix.html',P+'admin-crud-matrix.html',audit='admin-crud-matrix'),
 s('adm-crud-broken','CRUD Matrix · Could Not Be Read','app/admin-crud-matrix.html?broken=1',P+'admin-crud-matrix.html',audit='admin-crud-matrix-broken (source unreadable)'),
 s('adm-spec-overview','Project Spec · Overview (Stakeholder Landing)','admin-spec/s01-overview.html',B13+'s01-overview.html',audit='s01 Stakeholder Landing: Overview'),
 s('adm-spec-validation','Project Spec · Validation','admin-spec/s02-validation.html',B13+'s02-validation.html',audit='s02 Validation'),
 s('adm-spec-story','Project Spec · Story 07 Plans and Billing','admin-spec/s03-story-07-billing.html',B13+'s03-story-07-billing.html',audit='s03 Story Page (07 Billing)'),
 s('adm-spec-noaccess','Project Spec · No Access','admin-spec/s04-no-access.html',B13+'s04-no-access.html',audit='s04 No Access'),
 s('adm-spec-empty','Project Spec · Not Published','admin-spec/s04b-empty.html',B13+'s04b-empty.html',audit='s04b Empty (not published)'),
 s('adm-spec-suggest','Suggest a Change (R1)','admin-spec/s05-annotate.html',B13+'s05-annotate.html',audit='s05 Suggest a Change (R1)'),
 s('adm-spec-suggest-chat','Suggest a Change · Chat (R1)','admin-spec/s05-annotate.html?mode=chat',B13+'s05-annotate.html',audit='s05-chat'),
 s('adm-spec-suggest-sent','Suggest a Change · Sent (R1)','admin-spec/s05-annotate.html?state=sent',B13+'s05-annotate.html',audit='s05-sent'),
])
g('Design System (Reference)', [
 s('ds-baseline','Tokens and Components Baseline','app/baseline.html',P+'baseline.html','ref',audit='baseline (tokens + components)'),
 s('ds-patterns','Shared Patterns: Modal, Toast, Kebab','app/patterns.html','spec-design-v2-bundles/09-spec-design-system-tokens-v2/patterns.html','ref',audit='patterns (status patterns)'),
 s('ds-flow-map','Original Flow Map (Pass 10 Hub)','app/flow-map.html',P+'index.html','ref',audit='index (flow map)'),
])
SCREENS=[dict(r,group=gr,ver='2.0.0') for gr,rows in G for r in rows]
# ---- v2.2.0 additions (tool/v22): new screens keep their own stable ids ----
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'v22'))
import v22main as _v22
_rows, _groups = _v22.registry()
for _g in _groups: G.append((_g, []))
SCREENS += _rows
assert len({r['id'] for r in SCREENS})==len(SCREENS)
# ---- v2.3.0: journey-based IA (tool/v23/groups.py). Ids unchanged; group names and order change. ----
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'v23'))
import groups as _g23
SCREENS = _g23.regroup_sorted(SCREENS)
G[:] = [(_x, []) for _x in _g23.ORDER]
SECTIONS = _g23.SECTIONS
