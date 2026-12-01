# Changelog · alignsynch-web Prototype

The version the UI shows is read from `config/version.json`. Each release bumps it, adds an entry here, and commits the review files under `reviews/<version>/`. Dates are São Paulo time (UTC-3).

## 2.3.0 · 2026-11-30 · Nav, Settings and Docs
A rio.build-scoped change that affects AlignSynch: one app navigation, an IA grouped by journey, scoped settings, docs folded into the prototype, and a release gate. All 2.2.0 screen ids are kept. Five Studio pages are new. UX decisions are logged in `VALIDATION.md` (CPO Decisions, 2.3.0) and the evidence is in `UX-NAV-EVAL.md`.

**Navigation (every app screen, canonical `app/` and `v22/`)**
- One sidebar everywhere: Home · My Relationships · Templates · Chat · Payment (Initiator only), with Settings and Help in the sidebar foot. Before, there were two navs that disagreed and 127 dead links (`billing.html`, `settings.html`).
- Home is the Party Dashboard (`dash-i` and `dash-c`). `app-start` is marked Superseded. In the canonical screens, "Start" is now "Home".
- Role-aware doors. A Counterparty's Home, Settings, Help, Privacy Center and Notifications links open the Counterparty pages, which have no billing. Before, Help served the Initiator page, which includes billing topics. Payment is hidden for the Counterparty in the canonical sidebar too.
- Mobile bottom tab bar on the 2.3 app screens: Home · Relationships · Chat · More. The logo replaces the hamburger.
- Account menu: Settings · Privacy Center · Notifications · Help · Sign Out. Breadcrumbs link back. "Help for This Page" opens in-context help.
- Public Sign In opens the real Sign In screen (it used to open the signed-in Start page). The public template page's "Use This Template" opens the template modal.
- Fixed: the join-decline review badge read `join-s1`.

**Item #1: Docs folding**
- `config/docs-map.json` maps every screen (227) to its spec source, its guides and reference pages on the docs site, its flows, emails, settings and decisions, and maps every doc back to its screens. It is reviewer-only.
- Shell: a Spec and Docs strip under each screen title, a Spec and Docs card in the Review panel, and a new Docs index (`studio/docs.html`) that lists the 4 member screens with no guide yet.
- `config/help.json` holds end-user help only (56 app screens, both roles). Counterparty help never mentions billing. Build docs never reach members.
- Approved changes open five doc follow-ups: Decision Record, Requirement, User Help, Changelog Line, Dev and Implementation Notes. The version bump is gated on them (`config/release-gate.json`; Review Hub and Release Loop show the gate). The review export is schema 2 and carries `gate` and `followups`.

**Item #3: Scoped settings**
- `config/settings.json` (plus a schema) holds 52 settings. Each has a default, a range or enum, a scope (system, account, user, relationship), who can edit it, a status (◌ Proposed, ✓ Approved, 🔒 Locked), a rationale, citations and the screens it affects. The prototype reads it at runtime and overlays the token values.
- Settings dashboards per scope (`studio/settings-<scope>.html`) let you approve or propose a value inline, captured in the review JSON export as `setting:<key>`. "Download settings.json (Approvals Applied)" writes the agreed file.
- The 11 open Hermes decisions (PM-1 to PM-12, except PM-2) and the other placeholders now live in the registry as Proposed, re-checked against B2C SaaS practice. Changed from 2.2.0: payment retries move to smart retries over 14 days (final notice on day 10); the held invite sends itself on email confirm; export links need sign-in; the trust page publishes verified claims only; the support access grant is not offered.

**Other**
- Emails: footer links are real URLs (they were `#`), and `emails.json` says which screen each email's button opens. The email gallery shows it.
- `config/nav.json` describes the nav model as data. `config/version.json` now names the right repo (`riolabs-ai/rio-build-as2web`) and status.
- New docs: `UX-NAV-EVAL.md`, `NEXT-VERSION-RECOMMENDATIONS.md` (2.4.0 specs), `GRILL.md` (questions for Jaden), and `AlignSynch-v2.3-Review-Changes.md`.

## 2.2.0 · 2026-11-30 · Baseline Plus New Work
Replaces the planned 2.3.0. Everything from 2.0.0 is kept, with the same screen ids.

**Added: screens (all with stable review ids, at 390 and 1280)**
- Account lifecycle: Sign Up, Sign In (plus signed-out, error and session-expired states), Magic Link, Forgot and Reset Password (plus sent and expired), Email Verification and Verified.
- Onboarding path: member onboarding, the template modal, and a five-stage assisted wizard with Stage 6 (Align) locked until both parties finish.
- Party dashboards for both roles (with first-visit states), Relationship Admin, Notifications (both roles, plus empty), and Assessment Locked with the Opinions Locked chip.
- Settings for both roles: Profile, Security (sessions and devices), Notifications, Privacy, Your Data, Export Ready, Delete Account, Preferences, Deletion Scheduled and Account Deleted.
- Privacy Center for both roles, Sealed Answers explainer, Counterparty consent, and a public Trust page.
- Initiator-only billing: trial, Extra Week, card added, renewal, failed payment, final notice, cancel, cancelled, win-back, reactivated, Live (Card Added), and a neutral page for a Counterparty who opens a billing link.
- System states: 404, error, offline, invite expired, invite already used, template not found (in app and public), and a share card.
- Help and Support for both roles: Help Center, article, contact form and sent.
- Template Builder: new, edit, and the Co-Founders preset, driven by `schema/relationship-template.schema.json`.

**Added: tools and data**
- Token registry (`tokens/global.json`, `system.json`, `user.json`, `registry.schema.json`) and the Token Studio (live preview, local overrides, JSON export and import).
- Ten configurable SOP flows (`flows/*.json`) with SVG and Mermaid diagrams, a simulator and acceptance tests in Flow Studio.
- Thirty HTML emails (`emails/*.html`) plus `emails/emails.json`, with an email gallery at 600 and 375.
- Review layer: PIN sign-in for two reviewers, comment, request changes and approve per screen per version, the Review Hub, and JSON export meant for `reviews/<version>/`.
- Client, project and version switcher in the shell (`config/workspace.json`). RioLabs projects are an empty placeholder.
- `config/version.json`, this changelog, `RELEASE-LOOP.md` and `ONBOARDING-EVAL.md`.

**Closed gaps from 2.0.0:** Live (Card Added), Sign In, template not found, Assessment Paused and Opinions Locked, and the Aspect title help line.

## 2.0.0 · 2026-11-29 · Spec Baseline
The unified v2 Design Specification prototype: 92 screen states from the canonical project-spec HTML, with the logged fixes in `VALIDATION.md`.
