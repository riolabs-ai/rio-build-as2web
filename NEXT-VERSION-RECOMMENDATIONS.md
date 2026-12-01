# Next Version · 2.4.0 Recommendations and Implementation Specs

From the 2.3.0 UX, nav and usability evaluation (`UX-NAV-EVAL.md`), the audit (`tool/v23/audit.py`, before and after numbers in `VALIDATION.md`) and building 2.3.0. Ordered by priority. P0 is needed before stakeholder sign-off, P1 belongs in 2.4.0, and P2 can wait. Every item lists the screens it touches, what to build and how to check it's done. Open questions are in `GRILL.md`.

## P0 · Before Sign-Off

### 1. One mobile pattern everywhere (tab bar on canonical screens)
- **Why:** The 2.3 screens use a bottom tab bar at 390 and the canonical `app/` screens still use the drawer. Two mobile patterns in one app (UX-NAV-EVAL F-07).
- **Screens:** every `app/*.html` with the app sidebar (`app-myrel`, `rd-*`, `as-*`, `align`, `tpl-*`, `pay-*`, `chat`).
- **Build:** inject the `data-tabbar` block from `tool/v22/kit.py` `tabbar()` into canonical pages through a `build.py` NAV23 patch. Add `pb-24 md:pb-0` to the main column. Keep the drawer as "More". The Counterparty variant uses the `-c` targets.
- **Done when:** at 390, every app screen shows Home · Relationships · Chat · More, the review badge sits above the bar, and `audit.py` shows no overlap or overflow.

### 2. Merge the duplicate screens behind one model
- **Why:** 2.3.0 tags `app-start` and `set-account` Superseded but keeps them. There are still two create paths (classic and assisted wizard) and two relationship lists (`app-myrel` and the dashboard list) (F-05).
- **Build:** retire `app-start` and `set-account` from the Product Screens list (keep them under Design Reference with their ids). Make the assisted wizard the default with "Skip to the Full Form" (GRILL Q2). Move the stage model into `config/settings.json` (`stage.count`, `stage.6` already Locked) and render both wizards from it.
- **Done when:** one create entry point is reachable from Home, and the superseded ids appear only under Design Reference.

### 3. Tap targets and headings at 390
- **Why:** 2.2.0 and 2.3.0 have 22 screens with 10 or more tap targets under 44px (admin spec suggest screens about 190 each, `tb-*` about 20, `as-answer` 18). Wizard Stage 1–5 had no h1, and the join and pay screens had two h1s (F-09, F-10).
- **Build:** `min-h-[44px]` on admin-spec chips and list rows, on Template Builder controls and on answer-scale buttons (keep the visual size; extend the hit area with padding). One h1 per screen: the wizard's stage title becomes h1, and the join and pay page sub-titles become h2.
- **Done when:** `audit.py` shows zero screens with small targets in member flows, and h1 = 1 everywhere except emails.

### 4. Make the deploy private (GRILL Q10)
- **Build:** set `riolabs-ai/rio-build-as2web` private and turn on Vercel deployment protection with a protection bypass link for Walt. Update `config/version.json` deploy notes and the README warning.
- **Done when:** a logged-out curl returns 401 or the Vercel login page, and the bypass link works.

## P1 · 2.4.0

### 5. Real Admin Settings screens per scope
- **Why:** 2.3.0 has reviewer dashboards (`st-settings-*`) but no product screen where an admin changes a system value, or where an Initiator sees account-scope settings.
- **Build:** `adm-settings-system` (Admin rail, reads `config/settings.json`, shows 🔒 for Locked, history from the review export), `set2-account` (account scope: receipt email, default template, name pattern). Member-scope settings already live in `set2-*`; label each control with its settings key in review mode only.
- **Done when:** each `scope` in settings.json has a product screen, and `docs-map.json` links every setting to at least one screen.

### 6. Docs site backlinks and Title Case
- **Build:** publish `config/docs-map.json` and have each as2designui guide render "Screens This Describes" with prototype deep links. Fix nav titles: "If a Draft Can't Be Created", "Set Up Details, Settings and Aspects". Write guides for the 4 member screens with none (`rd-live-members-i`, `err-404`, `err-500`, `err-offline`).
- **Done when:** the Docs index shows zero "No Guide Yet" and every guide links back.

### 7. CI-checkable release gate
- **Build:** a static checker (`_tool/v23/gate_check.py` or a tiny Node script) that pools `reviews/<version>/*.json`, computes open follow-ups with the same rule as `ASR.gate()`, and fails if `config/version.json` was bumped while any are open. Run it in a GitHub Action on PRs to main.
- **Done when:** a PR that bumps the version with an open follow-up fails the check.

### 8. Email review inside the shell
- **Why:** emails are 30 dead ends by design and have no review badge (no scripts).
- **Build:** the shell wraps `emails/*.html` in a frame with an external badge and an "Opens: <screen>" button from `emails.json.opens`. Add a "Lifecycle Emails" timeline view per flow.
- **Done when:** every email can be approved from the shell, and audit no longer counts emails as unreviewable.

### 9. Notifications that deep-link into the right place
- **Build:** each notification row in `notif-i` and `notif-c` links to the screen its email `opens`, with role-aware targets. Add push as a Proposed channel in `notify.channels` only after PM-10 is approved.

### 10. Relationship detail navigation
- **Why:** relationship detail has tabs (Overview, Aspects, Members, Chat, Payment) that differ by state, and mobile users lose the tab row on scroll (F-08).
- **Build:** a sticky tab row at 390, Payment hidden for the Counterparty in tabs too (it already is in the sidebar), and a state chip (icon plus word) in the header.

### 16. Wire event states into the click path
- **Why:** 35 screens still have no inbound link (audit), for example `auth-forgot-sent`, `auth-reset`, `auth-reset-expired`, `auth-session-expired`, `bill-failed`, `bill-final`, `bill-renewal`, `bill-winback`, `as-locked`, `tb-new`, `tb-edit`, `sup-sent` and `err-invite-expired`. Reviewers reach them only from the shell list.
- **Build:** submit buttons go to their result state (Forgot → `auth-forgot-sent`, Contact → `sup-sent`, Template Builder entry from My Templates → `tb-new`), billing banners on `dash-i` and `pay-billing` link to the matching `bill-*` state under a "Preview States" reviewer menu, and the Counterparty crawl starts from `join-s1` (audit second root).
- **Done when:** the audit, run with roots `pub-home` and `join-s1`, shows only Studio, admin, design reference and email screens as unreachable. Also fix the one remaining broken link (`ds-flow-map` → `index.html`).

## P2 · Later

11. **Search across relationships, templates and help** in the app header (the canonical header has a search box; the 2.3 header doesn't).
12. **Keyboard shortcuts in the app** (`g h` Home, `g r` Relationships), shown in Help.
13. **Theme and language settings** (`user.theme`, `user.language` are Proposed in the registry) once copy is final.
14. **Settings history view**: a per-key timeline built from pooled review exports.
15. **Admin rail IA**: apply the journey grouping to the admin-spec screens, and give `crud` a real page title.

## rio.build Backlog (From Jaden, Not in 2.4.0 WIP)
Logged at Jaden's discretion note so it doesn't complicate work in progress. Pull in when 2.4.0 P0 is done.

- **B-1. Add prototype catalog work for review.** The as2protos catalog has newer work worth reviewing in the shell, starting with the QuizHub Help Center spec (https://app-as2protos.vercel.app/p/quizhub/quizhub/docs/specs/spec-help-center/help-center.html). Spec: register catalog pages as a "Catalog · For Review" group in `assets/screens.js` (external or copied, with stable ids such as `cat-help-center`), map them in `docs-map.json`, and compare the QuizHub Help Center against `sup-help` and `sup-help-c` as the candidate pattern for the AlignSynch Help Center (the Counterparty variant still carries no billing).
- **B-2. Review front-end pages as sections.** Long pages (public Home, Features, Pricing, dashboards) are reviewed today as one screen. Spec: tag page sections with `data-review-section="<id>"`, let the review badge and panel target a section (`<screen-id>#<section-id>`), and show per-section status in the Review Hub. Exports stay schema 2 with a `section` field on comments and decisions, so approvals can land on one hero or plan card without approving the whole page.

## Carry-Overs
- The 11 Hermes decisions are Proposed in `config/settings.json`. When Hermes approves them, run "Download settings.json (Approvals Applied)", commit the file, and close the doc follow-ups before the 2.4.0 bump.
- Trust claims "encrypted at rest" and "staff access logged" stay off the pages until engineering confirms them (PM-11).
