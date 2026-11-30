import html as H
from reg import add
from flows import FLOWS
from emails import EMAILS
G = 'Studio · Spec, Tokens, Flows and Review'
GE = 'Lifecycle Emails'
NAV = [('review', 'Review Hub', 'review.html'), ('tokens', 'Tokens', 'tokens.html'), ('flows', 'Flows', 'flows.html'), ('emails', 'Emails', 'emails.html'), ('touch', 'Touchpoints', 'touchpoints.html'), ('release', 'Release Loop', 'release.html')]
def page(key, title, body, data_page=None):
    nav = ''.join(f'<a href="{h}" {"aria-current=page" if k == key else ""}>{l}</a>' for k, l, h in NAV)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{H.escape(title)} · AlignSynch Studio</title>'
            f'<link rel="icon" href="../app/alignsynch-icon.png"><link rel="stylesheet" href="../app/assets/inter.css"><link rel="stylesheet" href="studio.css"></head>'
            f'<body data-page="{data_page or key}"><header class="top"><a class="brand" href="review.html"><img src="../app/alignsynch-icon.png" alt="">AlignSynch <span style="font-weight:500;color:var(--muted)">Studio</span></a><span class="pill" data-version>v2.2.0</span>'
            f'<nav class="tnav" aria-label="Studio">{nav}<a href="../index.html" target="_top">Prototype ↗</a></nav></header><main class="wrap" id="main">{body}</main>'
            f'<script src="../v22/kit.js"></script><script src="../assets/screens.js"></script><script src="../assets/review-store.js"></script><script src="../assets/review.js"></script><script src="studio.js"></script></body></html>')

def touch_rows():
    R = [('Public Website', 'site/*, v22/trust.html, v22/404.html', 'pub-home, pub-trust, err-404', 'Applied', 'Nav and Start Free applied 11-29; trust footer on all v2.2 pages. Site wireframes stay wireframes.'),
         ('Sign Up, Sign In, Magic Link, Reset, Verify', 'v22/sign-*.html, magic-link, forgot-*, reset-*, verify-*', 'auth-*', 'Applied', 'Tokens, Title Case, neutral errors (amber, never red), apricot-to-sage strength meter.'),
         ('Onboarding Modal and Assisted Wizard', 'v22/onboard-modal.html, assisted-s1…s5', 'onb-*', 'Applied', 'Six-stage stepper, Stage 6 · Align locked until accept.'),
         ('Party Dashboards (Both Roles)', 'v22/dashboard*.html', 'dash-*', 'Applied', 'Counterparty variants carry no plan, trial or price words (QA scan).'),
         ('Relationship Detail and Owner Tools', 'app/relationship-detail.html, v22/rd-live-card-added.html, relationship-admin.html', 'rd-*, dash-admin', 'Partial', 'v2.0 Relationship Detail invite-sent drift on the live site is a code gap, not a spec gap.'),
         ('Assessment and Align', 'app/assessment.html, align.html, v22/assessment-locked.html', 'as-*, align', 'Applied', 'Opinions Locked chip and Assessment Paused button added.'),
         ('Templates and Template Builder', 'app/templates.html, v22/template-builder*.html', 'tpl-*, tb-*', 'Applied', 'Schema-driven builder; template-not-found states.'),
         ('Settings, Privacy Center, Data', 'v22/settings-*.html, privacy-center*, sealed-answers*, consent.html', 'set2-*, prv-*', 'Applied', 'Both roles; Payment tab only for the Initiator.'),
         ('Billing Lifecycle', 'v22/billing-*.html', 'bill-*', 'Applied', 'Initiator only; Counterparty guard page.'),
         ('Notifications (In-App)', 'v22/notifications*.html', 'notif*', 'Applied', 'Icon + word; empty state.'),
         ('Help and Support', 'v22/help*.html', 'sup-*', 'Applied', 'Counterparty help hides payment topics.'),
         ('System States', 'v22/error.html, offline.html, invite-expired.html, invite-used.html, session-expired.html', 'err-*', 'Applied', 'No red; plain language; error code for support.'),
         ('Lifecycle Emails (30)', 'emails/*.html', 'em-*', 'Applied', 'Same palette, scale bar, Title Case headings; Counterparty emails have no billing words.'),
         ('Invite Link Preview (Open Graph)', 'v22/share-card.html', 'touch-og', 'Applied', 'No personal data in the preview.'),
         ('Toasts, Dialogs, Menus', 'v22/kit.js', 'all', 'Applied', 'role=status toasts, Esc closes dialogs, focus returns.'),
         ('Browser Tab Title and Favicon', 'every page', 'all', 'Applied', '"<Screen> · AlignSynch" with the brand icon.'),
         ('Data Export Files (ZIP Guide)', 'not mocked', '—', 'Gap', 'Guide text and file layout to be specced with engineering.'),
         ('Push or SMS Notifications', 'not in scope', '—', 'Not Planned', 'No push or SMS in v2.2 (PM question).'),
         ('Receipt PDF', 'emails/receipt.html', 'em-receipt', 'Partial', 'Email designed; PDF layout follows the email.')]
    cls = {'Applied': ('ok', '✓'), 'Partial': ('info', '◐'), 'Gap': ('warn', '◆'), 'Not Planned': ('mute', '—')}
    return ''.join(f'<tr><td class="k">{a}</td><td class="small"><code>{H.escape(b)}</code></td><td class="small"><code>{c}</code></td><td><span class="st {cls[d][0]}">{cls[d][1]} {d}</span></td><td class="small">{e}</td></tr>' for a, b, c, d, e in R)

def build():
    add('st-review', 'Review Hub · Status, Export, Import, Pool', G, 'studio/review.html', page('review', 'Review Hub',
        '<div class="row sp"><div><p class="pill" style="display:inline-block">Stakeholder Review</p><h1>Review Hub</h1><p class="lede">Every screen, flow and email, with each reviewer’s decision. Export your review as JSON and commit it under <code>reviews/&lt;version&gt;/</code>; the next round pools every committed file.</p></div><div id="rwho" class="small"></div></div>'
        '<div class="card" style="margin-bottom:14px"><div class="row sp"><div class="small">Reviewing <code id="rscope"></code></div><div class="row"><button class="btn pri" id="rexp">Export My Review JSON</button><label class="btn" for="rimp">Import JSON</label><input id="rimp" type="file" accept="application/json" multiple class="sr"><button class="btn" id="rload">Pool Committed Reviews</button></div></div></div>'
        '<div class="grid g3" id="rsum" style="grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin-bottom:14px"></div>'
        '<div class="grid side"><div class="card scroll"><div class="row" style="margin-bottom:8px"><label class="l sr" for="rf">Status</label><select id="rf"><option value="">All Statuses</option><option value="none">Not Reviewed</option><option value="commented">Commented</option><option value="partial">Approved by One</option><option value="approved">Approved by Both</option><option value="changes">Changes Requested</option></select><label class="l sr" for="rg">Group</label><select id="rg"></select></div><div id="rtab"></div></div>'
        '<div class="card"><h2>Open Notes for the Next Version</h2><div id="rreq"></div></div></div>'), note='Docs-site styling. Sign in from the shell’s Review panel (PIN).')
    add('st-tokens', 'Token Registry · Edit, Live Preview, Export and Import', G, 'studio/tokens.html', page('tokens', 'Tokens',
        '<p class="pill" style="display:inline-block">Token Registry</p><h1>Tokens</h1><p class="lede">Global constants, system variables and your own defaults, used across templates, relationships, Aspects, Opinions, results, micro-copy, names and emails. Edits save to this browser and show everywhere in the prototype at once. Locked tokens belong to the PM.</p>'
        '<div class="card" style="margin-bottom:14px"><div class="row sp"><div class="row"><label class="sr" for="tq">Search</label><input id="tq" type="search" placeholder="Search tokens"><label class="sr" for="tl">Level</label><select id="tl"><option value="">All Levels</option><option value="global">Global</option><option value="system">System</option><option value="user">User</option></select>'
        '<label class="sr" for="ts">Scope</label><select id="ts"><option value="">All Scopes</option>' + ''.join(f'<option>{s}</option>' for s in ['templates', 'relationships', 'sessions', 'aspects', 'opinions', 'assessments', 'gap-analysis', 'micro-copy', 'entity-display', 'emails']) + '</select><span id="tcount" class="small muted"></span></div>'
        '<div class="row"><button class="btn pri" id="texport">Export Overrides JSON</button><label class="btn" for="timport">Import JSON</label><input id="timport" type="file" accept="application/json" class="sr"><button class="btn" id="treset">Clear Overrides</button></div></div>'
        '<div class="row small" style="margin-top:10px"><span class="muted">Relationship Name Pattern:</span><button class="btn" data-preset="{{relationship.title}}">Title</button><button class="btn" data-preset="{{initiator.first}} and {{counterparty.first}}">First Names</button><button class="btn" data-preset="{{initiator.first}} as {{initiator.label}} and {{counterparty.first}} as {{counterparty.label}}">Names and Labels</button></div></div>'
        '<div class="grid side"><div id="tlist"></div><aside><div class="card" style="position:sticky;top:76px"><h2>Live Preview</h2><div id="tprev"></div><p class="small muted" style="margin-top:12px">Open <a href="../v22/dashboard.html">the dashboard</a> after changing the name pattern: the cards follow.</p></div></aside></div>'),
        note='Resolution: your override (localStorage) > user.json > system.json > global.json. Files: tokens/*.json.')
    add('st-flows', 'Flow Routines · Index', G, 'studio/flows.html', page('flows', 'Flows', '<p class="pill" style="display:inline-block">Flow Routines · SOP</p><h1>Flows</h1><p class="lede">Account and product lifecycle flows as plain JSON: trigger, steps, branches, settings you can change, the screens and emails each step opens, and acceptance tests. Approve each flow from its Review badge.</p><div class="grid g2" id="flist"></div>'))
    for f in FLOWS:
        add(f'st-flow-{f["id"]}', f'Flow · {f["name"]}', G, f'studio/flow.html?id={f["id"]}', page('flows', 'Flow', '<div id="fhead"></div><div class="grid side" style="margin-top:16px"><div class="grid"><div class="card"><h2>Diagram</h2><div class="diagram" id="fdiag"></div></div><div class="card scroll"><h2>Steps</h2><div id="fsteps"></div></div></div>'
            '<aside class="grid" style="align-content:start"><div class="card"><h2>Try It</h2><div id="fsim"></div></div><div class="card"><h2>Settings (SOP Logic)</h2><div id="fcfg"></div></div><div class="card"><h2>Grouped Artifacts</h2><div id="fart"></div></div><div class="card"><h2>Acceptance Tests</h2><div id="ftests"></div></div></aside></div>', 'flow'),
            note=f'flows/{f["id"]}.json · diagram flows/diagrams/{f["id"]}.svg')
    add('st-emails', 'Lifecycle Emails · Gallery', G, 'studio/emails.html', page('emails', 'Emails', '<p class="pill" style="display:inline-block">Lifecycle Emails</p><h1>Emails</h1><p class="lede">Every lifecycle email, rendered with sample data. Sources with tokens are in <code>emails/emails.json</code>.</p>'
        '<div class="grid side eside"><aside class="card"><div class="row sp"><span id="ecount" class="small muted"></span><label class="sr" for="eaud">Audience</label><select id="eaud"><option value="">Everyone</option><option value="initiator">Initiator</option><option value="counterparty">Counterparty</option><option value="both">Both</option><option value="member">Any Member</option></select></div><div id="elist"></div></aside>'
        '<div class="grid" style="align-content:start"><div class="card" id="emeta"></div><div class="card"><div class="row" style="margin-bottom:8px"><button class="btn" data-w="600">Desktop 600</button><button class="btn" data-w="375">Phone 375</button></div><div class="scroll"><iframe id="eframe" title="Email Preview" style="border:1px solid var(--line);border-radius:8px;height:900px;width:600px;max-width:none;background:#fff"></iframe></div></div></div></div>'))
    add('st-touchpoints', 'Design Spec v2.0 Coverage · Every Touchpoint', G, 'studio/touchpoints.html', page('touch', 'Touchpoints', '<p class="pill" style="display:inline-block">Design Spec v2.0</p><h1>Every Surface and Touchpoint</h1><p class="lede">Where the v2.0 rules (QuizHub tokens, Title Case, no red, icon plus word, 390 and 1280, the Counterparty never sees billing, trust copy) are applied.</p>'
        f'<div class="card scroll"><table class="tbl"><thead><tr><th>Surface</th><th>Files</th><th>Review Ids</th><th>Status</th><th>Notes</th></tr></thead><tbody>{touch_rows()}</tbody></table></div>'))
    add('st-release', 'Release Loop · Version and Changelog', G, 'studio/release.html', page('release', 'Release Loop', '<p class="pill" style="display:inline-block">Release Loop</p><h1>Review, Export, Commit, Apply, Bump, Push</h1><p class="lede">The version below comes from <code>config/version.json</code>. The loop is described in <code>RELEASE-LOOP.md</code>.</p>'
        '<div class="grid g2"><div class="card"><h2>Current Version</h2><div id="rv"></div></div><div class="card"><h2>The Loop</h2><ol class="small" style="padding-left:18px;margin:0">'
        '<li><b>Review.</b> Jaden and Walt sign in with their PIN and approve, comment or request changes on each screen.</li><li><b>Export.</b> Each reviewer exports <code>review-&lt;version&gt;-&lt;who&gt;-&lt;date&gt;.json</code>.</li><li><b>Commit.</b> Put it in <code>reviews/&lt;version&gt;/</code> and list it in that folder’s <code>index.json</code>.</li>'
        '<li><b>Apply.</b> Edit the static files for each change request; mark notes resolved.</li><li><b>Bump.</b> Raise the patch in <code>config/version.json</code> and add a CHANGELOG entry.</li><li><b>Push.</b> Push to <code>riolabs-ai/rio.build-as2web</code>; Vercel serves the repo root.</li></ol></div></div>'
        '<div class="card" style="margin-top:14px"><h2>Changelog (Top)</h2><pre id="rlog" class="small" style="white-space:pre-wrap;margin:0"></pre></div>'))
    for e in EMAILS:
        add(f'em-{e["id"]}', f'Email · {e["name"]}', GE, f'emails/{e["id"]}.html', role='counterparty' if e['audience'] == 'counterparty' else None, note=f'To: {e["audience"]} · When: {e["trigger"]} · Flow: {e["flow"]}')
