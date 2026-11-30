# Changelog · alignsynch-web Prototype

The version the UI shows is read from `config/version.json`. Each release bumps it, adds an entry here, and commits the review files under `reviews/<version>/`. Dates are São Paulo time (UTC-3).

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
