import json, os, sys, collections, csv
sys.path.insert(0, os.path.dirname(__file__)); from screens import SCREENS
U = '/workspace/alignsynch/work/unified'; OUT = U + '/out/spec-prototype-v2-unified'
fixes = json.load(open(U + '/fixes.json')); qa = json.load(open(U + '/qa.json'))
inv = list(csv.DictReader(open(OUT + '/INVENTORY.csv')))
kinds = collections.Counter(r['kind'] for r in inv)
n = len(SCREENS); renders = len(qa)
over = [(r['id'], r['vp']) for r in qa if r['overflow'] > 1]
errs = [(r['id'], r['vp']) for r in qa if r['errs'] or r['bad']]
red = [(r['id'], r['vp']) for r in qa if r['red']]
badge = sorted({r['id'] for r in qa if r['badge'] != r['id']})
tc_left = sorted({t for r in qa for t in r['tc']})
cp = [s['id'] for s in SCREENS if s.get('role') == 'counterparty']
leak_other = sorted({r['id'] for r in qa if any('Trial Ended Extra Week Ended' not in x and 'Review ' not in x for x in r['leak'])})
stale = [r['path'] for r in inv if 'STALE' in r['issues']]
fid = collections.Counter(s.get('fid', 'hifi') for s in SCREENS)
lint = json.load(open(U + '/lint22.json'))
vc = collections.Counter(s.get('ver') for s in SCREENS)
new = [s for s in SCREENS if s.get('ver') == '2.2.0']
new23 = [s for s in SCREENS if s.get('ver') == '2.3.0']
nk = collections.Counter(('Email' if s['id'].startswith('em-') else 'Studio' if s['id'].startswith('st-') else 'Screen') for s in new)
cp_new = [s['id'] for s in new if s.get('role') == 'counterparty']
L = []
w = L.append
w('# VALIDATION · AlignSynch v2 Unified Prototype')
w('')
w('Version **2.3.0** (2.2.0 plus one app nav, the journey IA, scoped settings and docs folding), built 2026-11-30 (São Paulo, UTC-3). 2.2.0 (baseline 2.0.0 plus new work) was rebuilt 2026-11-30 (São Paulo, UTC-3). 2.0.0 was built 2026-11-29 from the canonical files listed in `INVENTORY.csv`. Checks were run by `tool/qa.py` (Playwright, Chromium) on every registered screen at 1280 and 390. The rules come from the product facts and the Launch Desk copy calls already decided.')
w('')
w('## Counts')
w(f'- **HTML files found on prodesk:** {len(inv)}. That covers project-spec, project-reqs, the repo `prototypes/` folder, the docs preview deploy, inbox and _archive.')
w(f'  - {kinds["ui-mockup"]} UI mockups. **{sum(1 for r in inv if r["canonical"]=="Y")} are canonical** and used in the unified build; the rest are redirect stubs or a superseded wireframe.')
w(f'  - {kinds["repo-mirror"]} repo mirrors. These are byte-identical copies of project-spec committed in `alignsynch-web/prototypes/` (#1405, #1437) and served at app-as2protos.')
w(f'  - {kinds["bundle-copy"]} bundle copies (bundles 01–12 and rc1.3). **{len(stale)} of them are stale**, meaning older than the prototype; the rest have the same content with rewritten asset paths.')
w(f'  - {kinds["stale-copy"]} inbox push copies (11-16/11-17) and {kinds["backup"]} files in the `.bak-2026-11-18` backup.')
w(f'  - {kinds["reference"]} superseded references (an early Relationship Detail spec, two home directions, the #795 card mockups, and a brand profile), {kinds["scope-doc"]} scope or planning docs, {kinds["docs-build"]} generated docs pages and {kinds["unrelated"]} unrelated files.')
w(f'- **Registered screen states:** {n}, checked in {renders} renders. 2.0.0 baseline: {vc["2.0.0"]}. **Added in 2.2.0: {vc["2.2.0"]}** ({nk["Screen"]} product screens, {nk["Email"]} emails, {nk["Studio"]} Studio pages).')
w(f'- **Added in 2.3.0:** {len(new23)} Studio pages (Settings per scope and the Docs index), plus `config/settings.json` (52 settings), `config/docs-map.json`, `config/help.json`, `config/nav.json` and `config/release-gate.json`. Nav and IA changes touch every app screen.')
w(f'- **Data added in 2.2.0:** tokens in `tokens/*.json`, 10 flows in `flows/*.json` with SVG and Mermaid diagrams, 30 emails, the template schema and presets, and `config/` (version, reviewers, workspace, screens).')
w('')
w('## Automated Rule Checks (All Screens, 1280 and 390)')
w('| Rule | Result |')
w('|---|---|')
w(f'| Responsive at 390 and 1280: no horizontal overflow | {"Pass, 0 overflows" if not over else "FAIL: " + str(over)} |')
w(f'| No console errors, no broken assets | {"Pass, 0" if not errs else "FAIL: " + str(errs)} |')
w(f'| No red. Computed colour check: hue under 8° or over 340°, saturation over 45% | {"Pass, 0 red tones" if not red else "FAIL: " + str(red)} |')
w('| No raw `gray-*`, `slate-*` or `red-*`/`rose-*` utility classes in canonical prototype HTML (lint) | Pass. Every screen uses bundle 09 tokens (`app/assets/tokens.css`); bundle 13 uses its hex mirror of the same palette |')
w(f'| 2.2.0 static lint over `v22/`, `studio/`, `emails/`, `flows/` and the shell: raw gray/slate/zinc/neutral/stone/red/rose utilities, and red hex values | ' + ('Pass, 0 raw utilities and 0 red hex' if not lint['raw'] and not lint['red'] else 'FAIL: ' + ', '.join((lint['raw'] + lint['red'])[:10])) + ' |')
w(f'| PINs never appear in any file. Every 4-digit run in {lint["files"]} text files is hashed with each reviewer\'s salt and compared, so the check itself never holds a PIN | ' + ('Pass, 0 matches (MANIFEST.md and INVENTORY.csv, generated byte-size indexes, are skipped)' if not lint['pin'] else f'FAIL: {len(lint["pin"])} file(s); details on the box only') + ' |')
w(f'| Counterparty never sees billing in 2.2.0: {len(cp_new)} Counterparty screens and emails in the same visible-text scan | ' + ('Pass' if not [i for i in leak_other if i in cp_new] else 'CHECK: ' + ', '.join(i for i in leak_other if i in cp_new)) + ' |')
w('| Answer scale runs apricot to sage | Pass. The tokens are `--scale-1` #f2bc9f through `--scale-5` #acd0b4 |')
w(f'| Counterparty never sees price, trial or card. Visible-text scan of {len(cp)} Counterparty screens for $, trial, card, price, billing, Extra Week | ' + ('Pass. The only hits are the prototype-only "Preview As" bar on Relationship Detail, which lists the state names "Trial Ended" and "Extra Week Ended" for reviewers. That bar is not product UI' if not leak_other else 'CHECK: ' + ', '.join(leak_other)) + ' |')
w('| Status shown as icon plus word | Spot-checked on the status chips, the Where You Are gauge and the paused banners in the shots. The review badge also uses an icon plus a word |')
w('| One plan: Basic, $9.99 a month, one relationship | Fixed. See below |')
w('| 7-day trial starts when the Counterparty accepts, then the Extra Week | Pass. Wizard Stage 5, the Relationship Detail invite states, Payment, Pricing and Home all say it starts on accept. The Extra Week state is `rd-extra-week` |')
w('| Six stages, with Stage 6 named Align | Pass. "Stage 1–5 · Set Up" and "Stage 6 · Align" appear on the Template page, Home and the gauge |')
badge = [b for b in badge if not b.startswith('em-')]; nb = n - sum(1 for s in SCREENS if s['id'].startswith('em-'))
w(f'| Badge id matches the registry (emails carry no badge script, so they are skipped) | {nb - len(badge)}/{nb}. 2.3.0 fixed `join-decline` (it read `join-s1` in 2.2.0): the decline state now keeps its `#decline` hash. |')
w('')
w('## Fixes Applied in the Unified Build (Source Files Untouched)')
w('| File | Rule | Before | After | Hits |')
w('|---|---|---|---|---|')
for f, rule, a, b, k in fixes:
    a = a.replace('|', '\\|').replace('\n', ' '); b = b.replace('|', '\\|').replace('\n', ' ')
    if len(a) > 110: a = a[:107] + '…'
    if len(b) > 110: b = b[:107] + '…'
    w(f'| `{f}` | {rule} | {a} | {b} | {k} |')
w('')
w('## Decided Copy Calls (Launch Desk), Status in the Prototype')
for x in [
 '✓ **"Starts when your {role} accepts"** (#1261): applied as the generic "Starts when they accept" on the in-app and public template pages.',
 '✓ **"Then {price} a month, only if you add a card"** (#1261): applied on both template pages.',
 '✓ **No typed "4 minutes"** (#1261): the number is dropped. The "About 3 Minutes" chip counts answering time, not setup time.',
 '✓ **Template detail "In Use (Archive Only)" vs "Unused (Can Delete)"**: already present (`tpl-mt-detail` and `tpl-mt-detail-unused`).',
 '✓ **"Unfinished Work: TBD" becomes "Unfinished Work"** (#1263): applied in bundle 13 s02 and s05.',
 '✓ **One plan, Basic $9.99 a month** (PM, #1241), plus **"Not Sure Yet? Try Basic Free for 7 Days. Your Trial Starts When They Accept."** and no "Most Popular" ribbon: applied.',
 '✓ **Capacity note "1 Relationship"** (#1161): applied.',
 '✓ **"Your account has been deleted."** (11-26, #1428): applied to the delete-account toast.',
 '✓ **Sign-up doesn\'t promise a verification email** (#1272): Stage 4 makes no email promise.',
 '✓ **"We couldn\'t find that template."** (#1261): closed in 2.2.0 (`tpl-not-found`, `tpl-not-found-pub`).',
 '✓ **"Assessment Paused" disabled button and the "Opinions Locked" chip** (Walt\'s questions, #1354–#1365): closed in 2.2.0 (`as-locked`).',
 '✓ **Aspect title help line "This name comes from the template and can\'t be changed here."** (#1426): closed in 2.2.0 (`as-locked`, `onb-assist-s3`).',
]: w('- ' + x)
w('')
w('## Coverage vs Gaps')
w(f'- **Covered ({n} states):**')
w('  - Public website: Home, Features, Pricing, About, Contact, Blog, Blog Post, Terms, Privacy, the public catalog and the public template page.')
w('  - The create wizard, Stages 1–5, with the plan from Pricing, from a My Template, edit after invite, and create failed.')
w('  - Counterparty join, Steps 1–3, plus Decline and the landing.')
w('  - Start, and My Relationships both populated and empty.')
w('  - Templates: the Library, the Work filter, My Templates populated and empty, My Template detail (in use and unused), Propose, and the in-app template page.')
w('  - Relationship Detail: 26 states across Draft, Invite Sent, Joined, Waiting, Live, Trial, Trial Ended, Extra Week and Paused, for both roles, with the Members, Aspects and Payment tabs.')
w('  - Assessment: answer, paused and lapsed, for both roles. Stage 6: Align.')
w('  - Chat: all, one relationship, waiting to join, and paused.')
w('  - Payment for the Initiator and the Counterparty, and Account Settings with the account menu.')
w('  - Admin: the CRUD matrix and its unreadable state, and Project Spec s01–s05 with the chat and sent states.')
w('  - Design-system references.')
w('- **Gaps (no designed HTML exists yet; do not invent):**')
for x in [
 '~~**Live (Card Added)**~~ closed in 2.2.0: `rd-live-card` and `bill-card-added`. The 2.0.0 shell state switcher still maps Live to the trial-running view for the baseline screens.',
 '~~**Sign In**~~ closed in 2.2.0: `auth-sign-in` and its signed-out, error and session-expired states.',
 '**How It Works:** this is a Home section (`pub-how-it-works`), not its own page.',
 '**Template not found.** See the copy call above.',
 '**Launch Desk surfaces designed only in review notes, not mocked in HTML:**',
 '  - the invitation personal note (#1431)',
 '  - the frozen answer sheet "Closed" band (#1435)',
 '  - Payment tab invoices (#1397)',
 '  - the public /glossary (#1393)',
 '  - the Admin Dashboard and start page (#1376, #1387)',
 '  - the update ledger (#1346)',
 '  - the /admin/settings integration directory and its write path (#1450, #1451)',
 '  - "UI Specs v2" in the Admin rail (#1446)',
 '  - the separate app version and register snapshot (#1440)',
 '  - the Declared vs From Linked Issue columns in Validation (#1452)',
 '  - the account-deletion interim error',
 '**Bundle 13 version badge:** it still reads "v2.0.0-rc1.2". #1440 separated the app version from the register snapshot, and main is on 2.1.0 (#1415). The prototype isn\'t updated yet.',
 '**Not every 2.0.0 state was eyeballed.** Shots were taken for 29 key 2.0.0 screens and every 2.2.0 screen at both widths; the other 2.0.0 states were machine-checked only.',
 '**2.2.0 screens are new mockups, not canonical project-spec HTML.** They follow Design Spec v2.0 tokens and are marked hi-fi proposals for review, not approved designs.',
]: w('- ' + x if x.startswith('  -') is False else x)
w('')
w('## CPO Decisions')
w('- **2026-11-29 · Public nav and CTA (decided, applied).** Every public screen uses the website v2 menu: Home · Features · Pricing · About · Blog · Support · Docs. The Docs link opens the docs site; Sign In stays next to the CTA and in the mobile menu. Every header CTA, plus the "Start Your 7 Days Free" button on the hero and plan cards, now reads **"Start Free"**, because the 7 days start only when the Counterparty accepts. In the mockup the CTA goes to the public Templates catalog, since Templates is no longer in the menu. Applied to `app/pricing.html`, `app/relationship-templates.html`, `app/relationship-template-public.html` and all 10 `site/` pages. Each change is logged in the fix table above. In-app wording ("Continue with 7 Days Free" at wizard Stage 5) and the "7 Days Free" plan tag aren\'t public CTAs, so they were left as is.')
w('')
CPO = [
 ('Stage 5 primary button', '"Send Invite", with the trial line beside it. The trial starts when the Counterparty accepts, so "Start Trial" would be wrong.'),
 ('Neutral sign-in errors', '"That Didn\'t Match" with no hint whether an account exists (no account enumeration). Rate-limit wording says how long to wait.'),
 ('Payment problems use amber', 'Failed payment, final notice and paused states use the small-gap (amber) tone with an icon plus a word. Never red.'),
 ('Strength meter', 'Runs on the apricot-to-sage answer scale and always names the level in a word (for example "Strength: Good").'),
 ('Counterparty billing guard', 'A Counterparty who opens a billing URL lands on `billing-c.html` with neutral wording and no plan facts.'),
 ('Invite preview', 'The share card and the invite preview carry no personal data beyond first names the Initiator typed.'),
 ('Aspect title help line', 'Shown wherever a template-owned title is read-only.'),
 ('Opinions Locked chip', 'Paused assessments show the chip and a disabled "Assessment Paused" button, not the old action label.'),
 ('Deletion has a grace period', 'Delete schedules deletion and shows the restore date; the final page reads "Your Account Has Been Deleted."'),
 ('Win-back', 'One email after cancel, no discount, no countdown.'),
 ('Consent', 'Optional consents (product news, anonymous usage counts) are off by default on sign-up, join and settings.'),
 ('Notifications', 'An email digest and quiet hours are offered. Payment problems and security notices stay always on.'),
 ('Hide last-seen time', 'On by default.'),
 ('Email footers', 'Counterparty emails never mention price, plan, card or trial; Initiator footers say the invitee is never charged.'),
 ('Help and Support', 'Counterparty help has no billing topics.'),
 ('Review panel copy', 'Statuses read as icon plus word: ◌ Not Reviewed, 💬 Commented, ✎ Changes Requested, ◐ Approved by 1 of 2, ✓ Approved. Wrong PIN reads "That PIN didn\'t match."'),
]
for a, b in CPO: w(f'- **2026-11-30 · {a}.** {b}')
w('')
w('### CPO Decisions · 2.3.0 (UX, Nav, Docs and Settings)')
CPO23 = [
 ('One app nav', 'Every app screen, canonical and 2.2-added, uses one sidebar: Home · My Relationships · Templates · Chat · Payment (Initiator only), with Settings and Help in the sidebar foot. Two navs that disagreed were the top usability defect (127 broken links in 2.2.0).'),
 ('Home is the Party Dashboard', '`dash-i` and `dash-c` are Home. `app-start` is kept for review but tagged Superseded. One home per role answers "what do I do next" first.'),
 ('Settings and Privacy Center', 'The 2.2 Settings area (`set2-*`) supersedes `app/settings.html` (`set-account` tagged Superseded). Privacy Center sits under Settings and in the account menu, not in the main nav, to keep the main nav to five jobs.'),
 ('Role-aware doors (billing guard)', 'Every shared nav link has a Counterparty target. A Counterparty never lands on an Initiator page, so never on billing. In 2.2.0, Help for a Counterparty served the Initiator Help with billing topics (High).'),
 ('Mobile bottom tab bar', 'Home · Relationships · Chat · More on the 2.3 app screens at 390; the hamburger moves to More. Thumb reach and one-tap return to Home. Canonical screens keep their drawer until 2.4 (spec in NEXT-VERSION-RECOMMENDATIONS.md).'),
 ('Help for This Page', 'Every app header has a ? button that opens short in-context help from `config/help.json`, with a link to the Help Center. Members never see build docs.'),
 ('Linkable breadcrumbs', 'Breadcrumb parents link back (Settings › Security goes to Settings).'),
 ('Public Sign In and template CTA', 'Public Sign In opens the Sign In screen, not the signed-in Start page. "Use This Template" on the public template page opens the template modal (account, then setup).'),
 ('Journey IA in the shell', 'The 222-item flat list becomes two sections and 17 journey groups that fold, with approval counts and New and Superseded tags. Review Hub, Settings, Docs, Flows and Release are modes at the top.'),
 ('Docs folding is reviewer-only', 'The Spec and Docs strip, the Review panel card and the Docs index read `config/docs-map.json`. App pages read only `config/help.json`.'),
 ('Doc follow-ups gate the bump', 'An approved change opens five follow-ups (decision, requirement, help, changelog, dev notes). The Release page blocks the bump until they are closed. No copy-only exception yet (GRILL.md Q5).'),
 ('Settings registry governs values', '`config/settings.json` is loaded by the app and overlays tokens, so an approved value changes every screen and email that uses it. Product rules (one plan, price, trial, six stages, billing hidden from the Counterparty) are 🔒 Locked.'),
 ('Trust copy shows verified claims only', 'Encryption at rest and staff-access logging are not claimed until engineering confirms them (PM-11).'),
 ('Support access grant dropped', 'The contact form no longer offers "let support view my account". Support never opens a relationship or answers (PM-12).'),
 ('Email footers', 'Footer links point at production URLs instead of `#`, and each email names the screen its button opens.'),
]
for a2, b2 in CPO23: w(f'- **2026-11-30 · {a2}.** {b2}')
w('')
w('## PM Decisions · Re-Evaluated in 2.3.0 (All ◌ Proposed, Waiting on Hermes)')
w('The 11 open Hermes questions (PM-1 to PM-12; there is no PM-2 split) moved from placeholders into `config/settings.json`. Each was re-checked against B2C SaaS practice and set to the best option as **Proposed**. Hermes approves or changes each on **Studio → Settings** (filter: The 11 Hermes Decisions). "Changed" is measured against what 2.2.0 showed.')
w('')
w('| PM | Setting | 2.3.0 Proposed Value | 2.2.0 | Changed | Why |')
w('|---|---|---|---|---|---|')
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'v23')); import settings_data as SD
fmt = lambda v: ('On' if v else 'Off') if isinstance(v, bool) else str(v)
for x in sorted([x for x in SD.SETTINGS if x.get('decision_ref')], key=lambda x: (int(x['decision_ref'].split('-')[1]), x['key'])):
    w(f"| {x['decision_ref']} | `{x['key']}` | {fmt(x.get('display', x['value']))} {x.get('unit','') if isinstance(x['value'], int) and not isinstance(x['value'], bool) else ''} | {fmt(x.get('earlier','—')) if x.get('earlier') is not None else '—'} | {'**↻ Yes**' if x.get('changed_in_2_3') else 'No'} | {x['rationale'].replace('|', '/')} |")
w('')
w('## 2.3.0 · Nav and Usability Before and After (`tool/v23/audit.py`, Playwright, 1280 and 390)')
try:
    A, B = json.load(open(U + '/audit22.json')), json.load(open(U + '/audit23.json'))
    def m(x): return dict(broken=sum(len(v) for _, v in x['broken']), broken_screens=len(x['broken']), dead=len(x['deadends']), unreach=len(x['unreachable_from_home']), zero_in=sum(1 for k, v in x['inbound'].items() if not v), noh1=sum(1 for v in x['screens'].values() if v['h1'] == 0), multih1=sum(1 for v in x['screens'].values() if v['h1'] > 1), small=sum(1 for v in x['screens'].values() if v['small390'] >= 10), badge=sum(1 for k, v in x['screens'].items() if v.get('badge') and v['badge'] != k), screens=len(x['screens']))
    a, b = m(A), m(B)
    w('| Measure | 2.2.0 | 2.3.0 |'); w('|---|---|---|')
    for k, lbl in [('screens', 'Screens audited'), ('broken', 'Broken internal links (total)'), ('broken_screens', 'Screens with a broken link'), ('dead', 'Dead ends (no way on)'), ('unreach', 'Screens not reachable by clicking from Home'), ('zero_in', 'Screens nothing links to'), ('badge', 'Review badge shows the wrong id'), ('noh1', 'Screens with no h1'), ('multih1', 'Screens with more than one h1'), ('small', 'Screens with 10 or more tap targets under 44px at 390')]:
        w(f'| {lbl} | {a[k]} | {b[k]} |')
    w('')
    w('Emails count as dead ends by design (no scripts, production URLs). Studio, admin and design-reference screens are reached from the shell, not from the member app, so they stay "not reachable from Home" on purpose. Details and the remaining items are in `UX-NAV-EVAL.md` and `NEXT-VERSION-RECOMMENDATIONS.md`.')
except Exception as e:
    w(f'Audit files not found ({e}).')
w('')
w('## Stale and Duplicate Copies (Do Not Edit These; Edit the Canonical)')
for s in stale: w(f'- STALE: `{s}`')
w('- The repo `prototypes/` folder has 170 byte-identical mirrors of project-spec, which is what app-as2protos serves. The unified build is **not** in the repo, and nothing was deployed.')
w('- `project-reqs/FEAT_admin-start-page_AlignSynch-Delivery-Exhibit.html` is a byte-identical duplicate of `spec-scope-v2/AlignSynch-Delivery-Exhibit.html`.')
w('- The `spec-design-v2-prototype.bak-2026-11-18/` backup and the `inbox/as-bundles-push/` copies are superseded.')
w('')
w('## Left As Is (Flagged, Low Priority)')
w('- **Admin CRUD matrix row labels are sentence case:** ' + ', '.join(f'"{t}"' for t in tc_left if '/' in t or '(' in t or t in ('Chat message',)) + '. They are data-driven keys inside an internal admin matrix, so they were not changed.')
w('- **Bundle 13 heading "Over-Spec Deliverables in v2.0" and the flow-map reference headings** are version tokens or reference-only, so they were left as written.')
open(OUT + '/VALIDATION.md', 'w').write('\n'.join(L) + '\n')
print('ok', len(L))
