# AlignSynch v2.3.0 Review: Changes

**Prototype:** [rio-build-as2web.vercel.app](https://rio-build-as2web.vercel.app). 2.3.0 is the default version; 2.2.0 and the 2.0.0 baseline stay selectable.
**Reviewers:** Jaden Black, Walt Johnson. **PM decisions:** Hermes.
**How we use this doc:** we draft each change here, grill it, then mark it Confirmed. Confirmed changes go into the next version, and each one opens its doc follow-ups.

Status key: Draft, Discussing, Confirmed, Implemented (in the prototype, waiting on your review), Parked.

| # | Change | Status |
|---|---|---|
| #1 | Fold the Build Docs Into the Prototype | **Implemented in 2.3.0** (review it; grill Q3–Q5) |
| #2 | Navigation | **Implemented in 2.3.0** as part of #4 |
| #3 | Settings Scopes | **Implemented in 2.3.0**. Values are ◌ Proposed, waiting on Hermes and both reviewers |
| #4 | UX, Nav and Usability Redesign | **Implemented in 2.3.0** (phase 1); phase 2 specs for 2.4.0 |

---

## Release Rule (applies to every confirmed change)

A change counts as released only after its doc follow-ups are closed. The version bump waits for them. **Now enforced in the prototype:** the Review Hub lists the follow-ups for every approved change, and the Release Loop page shows ✓ Bump Allowed or ◆ Bump Blocked (`config/release-gate.json`).

| Follow-up | Where it lives |
|---|---|
| Decision record | `VALIDATION.md` (CPO or PM Decisions) in project-spec |
| Requirement update | Spec DEFINED file, or `config/settings.json` for a setting |
| User help | as2designui.vercel.app guides and `config/help.json` |
| Changelog line | `CHANGELOG.md` |
| Dev and implementation notes | `NEXT-VERSION-RECOMMENDATIONS.md` or the bundle README |

---

## #1 Fold the Build Docs Into the Prototype

**Status:** Implemented in 2.3.0

**What's built**
- Every screen links to its spec and guide pages. In the shell, a Spec and Docs strip sits under the screen title, and the Review panel has a Spec and Docs card (`config/docs-map.json`, 227 screens, 59 docs and flows).
- Each doc links back to the screens it describes on **Studio → Docs**. That page also lists the member screens with no guide yet: `rd-live-members-i`, `err-404`, `err-500`, `err-offline`.
- Members see only in-context help: a "Help for This Page" button on every app page (`config/help.json`). Counterparty help never mentions billing. Build docs stay reviewer-only.
- Every approved change opens its five doc follow-ups automatically, and the version bump is gated on them. Review exports carry the follow-ups and the gate.

**Open questions → GRILL.md**
- Q3: the docs stay at as2designui with a docs-map feed (my pick), or move into the repo?
- Q4: who closes the follow-ups (my pick: I draft, the approving reviewer ticks)?
- Q5: a copy-only exception (my pick: Changelog Line only)?
- End-user help is a shorter in-app version, not the guide pages (built that way).

**Answers**
- _(to fill in)_

---

## #2 Navigation

**Status:** Implemented in 2.3.0, folded into #4.

**Jaden's notes**
- "The features and UI in general are fantastic progress but all links." The nav needed a review now that the feature set has grown.

---

## #3 Settings Scopes

**Status:** Implemented in 2.3.0. Every value below is live in the prototype. ◌ Proposed values wait on Hermes and both reviewers.

**What's built**
- `config/settings.json` (versioned, with a schema) holds 52 settings. Each has a default, a range or options, a scope, who can edit it, a status (◌ Proposed, ✓ Approved, 🔒 Locked), a rationale, sources and the screens it touches. The app reads it at runtime, so changing a value changes every screen and email that uses it.
- **Studio → Settings** has one dashboard per scope (System, Account, User, Relationship). You can approve a value or propose a different one inline. Both land in your review JSON export as `setting:<key>`. "Download settings.json (Approvals Applied)" writes the agreed file to commit.
- The 11 Hermes questions and the other placeholders now live here. Filter "The 11 Hermes Decisions" to see them together.

**Scopes**
- **System** (admin only): product rules and lifecycle timings, the same for everyone.
- **Account** (the paying Initiator): billing contact and defaults.
- **User** (each person): notifications, privacy, consent and display.
- **Relationship** (both people): role labels, reminders and chat.

**Current values**

**System · Admin Only** (35)

| Setting | Key | Current Value | Range or Options | Status | PM | Changed in 2.3 |
|---|---|---|---|---|---|---|
| Plan Name | `plan.name` | Basic | — | 🔒 Locked |  |  |
| Plan Price | `plan.price` | $9.99 | — | 🔒 Locked |  |  |
| Relationships per Plan | `plan.covers` | 1 | — | 🔒 Locked |  |  |
| Free Trial Length | `trial.days` | 7 days | — | 🔒 Locked |  |  |
| Trial Starts On | `trial.starts_on` | counterparty-accepts | counterparty-accepts | 🔒 Locked |  |  |
| Extra Week Length | `extra_week.days` | 7 days | — | 🔒 Locked |  |  |
| Extra Weeks per Relationship | `extra_week.count` | 1 | — | 🔒 Locked |  |  |
| Number of Stages | `stage.count` | 6 | — | 🔒 Locked |  |  |
| Stage 6 Name | `stage.6` | Align | — | 🔒 Locked |  |  |
| Counterparty Sees Billing | `billing.visible_to_counterparty` | Off | — | 🔒 Locked |  |  |
| When Answers Are Revealed | `answers.reveal` | both-finish | both-finish | 🔒 Locked |  |  |
| Tone for Problems | `ui.problem_tone` | amber | amber | 🔒 Locked |  |  |
| Invite Link Expiry | `invite.expiry_days` | 14 days | 3–30 | ◌ Proposed | PM-3 |  |
| Invite Reminder | `invite.reminder_before_days` | 2 days before expiry | 1–7 | ◌ Proposed | PM-3 |  |
| Send the Held Invite When Email Is Confirmed | `invite.auto_send_on_verify` | On | — | ◌ Proposed | PM-8 |  |
| Account Deletion Grace Period | `retention.deletion_grace_days` | 30 days | 7–30 | ◌ Proposed | PM-4 |  |
| Shared Answers While Deletion Is Pending | `retention.shared_during_grace` | normal-until-date | normal-until-date · frozen-read-only · removed-immediately | ◌ Proposed | PM-4 |  |
| Other Person Keeps Finished Results For | `retention.shared_results_after_close_days` | 30 days after the deletion date | 0–90 | ◌ Proposed | PM-4 |  |
| Data Export Link Lifetime | `retention.export_link_days` | 7 days | 1–14 | ◌ Proposed | PM-5 |  |
| Export Download Needs Sign-In | `retention.export_requires_sign_in` | On | — | ◌ Proposed | PM-5 | ↻ Yes (was not specified) |
| Failed Payment Retries | `billing.dunning_mode` | smart | smart · fixed | ◌ Proposed | PM-6 | ↻ Yes (was fixed (days 2 and 5)) |
| Retry Window | `billing.dunning_window_days` | 14 days | 7–21 | ◌ Proposed | PM-6 | ↻ Yes (was 7) |
| Retry Wording | `billing.dunning_retry_copy` | over the next 2 weeks | — | ◌ Proposed | PM-6 | ↻ Yes (was 2 and 5) |
| Final Notice Day | `billing.dunning_final_notice_day` | 10 days after the failed charge | 5–14 | ◌ Proposed | PM-6 | ↻ Yes (was day 5) |
| Win-Back Offer | `winback.offer` | none | none · extra-week · discount | ◌ Proposed | PM-7 |  |
| Win-Back Emails | `winback.emails` | 1 | 0–2 | ◌ Proposed | PM-7 |  |
| Extra Week After a Paid Plan Lapses | `extra_week.after_paid_lapse` | Off | — | ◌ Proposed | PM-7 |  |
| Custom Roles and Permissions | `roles.custom` | Off | — | ◌ Proposed | PM-9 |  |
| Notification Channels | `notify.channels` | email+in-app | email+in-app · email+in-app+push · email+in-app+push+sms | ◌ Proposed | PM-10 |  |
| Trust Page Claims | `trust.publish_rule` | verified-only | verified-only · all-drafted | ◌ Proposed | PM-11 | ↻ Yes (was all drafted claims shown) |
| Support Access to an Account | `support.access_grant` | not-offered | not-offered · member-granted-72h | ◌ Proposed | PM-12 | ↻ Yes (was setting shown in Privacy (build it?)) |
| My Templates in Basic | `templates.my_templates_in_basic` | On | — | ◌ Proposed | PM-1 |  |
| Delete or Archive a My Template | `templates.delete_policy` | delete-unused-archive-used | delete-unused-archive-used · archive-only | ◌ Proposed | PM-2 |  |
| Sign-In Error Wording | `auth.signin_errors` | neutral | neutral | ◌ Proposed |  |  |
| Stay Signed In | `auth.session_days` | 30 days | 1–90 | ◌ Proposed |  |  |

**Account · The Paying Initiator** (4)

| Setting | Key | Current Value | Range or Options | Status | PM | Changed in 2.3 |
|---|---|---|---|---|---|---|
| Plan | `account.plan` | Basic | — | 🔒 Locked |  |  |
| Send Receipts By Email | `account.receipt_email` | On | — | ◌ Proposed |  |  |
| Relationship Name Pattern | `account.name_pattern` | {{goal}} | — | ◌ Proposed |  |  |
| Default Template for New Relationships | `account.default_template` | none | — | ◌ Proposed |  |  |

**User · Each Person** (8)

| Setting | Key | Current Value | Range or Options | Status | PM | Changed in 2.3 |
|---|---|---|---|---|---|---|
| Email Digest | `user.notify.digest` | instant | instant · daily · weekly | ◌ Proposed |  |  |
| Quiet Hours | `user.notify.quiet_hours` | off | — | ◌ Proposed |  |  |
| Security and Payment Notices | `user.notify.security_and_payment` | On | — | 🔒 Locked |  |  |
| Hide My Last-Seen Time | `user.privacy.hide_last_seen` | On | — | ◌ Proposed |  |  |
| Product News Emails | `user.consent.product_news` | Off | — | ◌ Proposed |  |  |
| Anonymous Usage Counts | `user.consent.usage_counts` | Off | — | ◌ Proposed |  |  |
| Theme | `user.theme` | system | system · light · dark | ◌ Proposed |  |  |
| Language | `user.language` | en | en | ◌ Proposed |  |  |

**Relationship · Both People** (5)

| Setting | Key | Current Value | Range or Options | Status | PM | Changed in 2.3 |
|---|---|---|---|---|---|---|
| Role Labels | `rel.role_labels` | {{initiator_label}} / {{counterparty_label}} | — | ◌ Proposed |  |  |
| Answer Reminders | `rel.reminder_rhythm` | weekly | off · weekly · every-2-weeks | ◌ Proposed |  |  |
| Relationship Chat | `rel.chat` | On | — | ◌ Proposed |  |  |
| Changing Aspects After Invite | `rel.aspect_changes` | propose-and-accept | propose-and-accept | 🔒 Locked |  |  |
| Who Can Pause the Relationship | `rel.pause_by` | initiator | initiator · either-person | ◌ Proposed |  |  |

**The 11 Hermes decisions, re-checked.** I re-evaluated each one against B2C SaaS practice before setting it. Changed from what 2.2.0 showed:
- **PM-6 Failed payments:** smart retries over 14 days, final notice on day 10, pause on day 14. In 2.2.0 it was fixed retries on days 2 and 5 and a pause on day 7. Stripe's default is smart retries, up to 8 attempts within 2 weeks; a longer window recovers more cards, and a pause never deletes anything.
- **PM-8 Held invite:** it sends itself the moment the email is confirmed. 2.2.0 left this undecided and the prototype waited for a second press. The Initiator already pressed Send Invite, so confirming the email is a gate, not a new decision.
- **PM-5 Export link:** it now needs sign-in to download, on top of the 7-day expiry. Exports hold sealed answers.
- **PM-11 Trust claims:** only verified claims are published (sealed answers, never sold, TLS in transit, download and delete). "Encrypted at rest" and "staff access logged" wait for engineering.
- **PM-12 Support access:** not offered. Support never opens a relationship or answers.
- **Unchanged:** PM-1 My Templates in Basic (yes); PM-2 delete if unused, archive if used; PM-3 invite expiry 14 days with one reminder 2 days before; PM-4 deletion grace 30 days, everything works as normal until the date, and the other person keeps shared results 30 days after close; PM-7 no win-back offer, one email, no Extra Week after a paid lapse; PM-9 no custom roles (role labels can be renamed); PM-10 email and in-app only, push later, never SMS.

Earlier grill-card picks weren't visible to me, so "changed" is measured against the 2.2.0 placeholders.

**Open questions → GRILL.md Q8 (dunning window), Q9 (who approves settings)**

---

## #4 UX, Nav and Usability Redesign

**Status:** Implemented in 2.3.0 (phase 1). Phase 2 specs are in `NEXT-VERSION-RECOMMENDATIONS.md`.

**What I found** (full table with severities and screen ids in `UX-NAV-EVAL.md`)
- **High:** a Counterparty could reach billing by navigation, because Help served the Initiator page. Fixed with role-aware links and Payment hidden.
- **High:** two navs that disagreed, with 128 broken links across 56 screens. Now 1 (a design-reference link).
- **High:** 141 of 222 screens couldn't be reached by clicking from Home. Now 75; most of the rest start from the invite email or are shell-only build pages.
- **Medium:** two homes, two settings areas, Sign In that opened a signed-in page, no mobile nav pattern, and 22 screens with 10 or more tap targets under 44px.
- **Low:** headings, orphan states, the join-decline badge (fixed), the email footer `#` links (fixed), the docs-site Title Case, and the shell's flat 222-item list.

**What's built**
- One app nav everywhere: Home · My Relationships · Templates · Chat · Payment (Initiator only), with Settings and Help in the foot. The account menu has Settings, Privacy Center, Notifications, Help and Sign Out.
- Home is the Party Dashboard. The old Start page and the old Settings page are tagged Superseded.
- Mobile bottom tabs on the 2.3 app screens: Home · Relationships · Chat · More.
- Linkable breadcrumbs, Help for This Page, real Sign In from the public site, and the template modal from the public template page.
- The shell is grouped by journey (Product Screens, then Build and Review) with folding groups, approval counts, New and Superseded tags, and a modes bar (Review Hub · Settings · Docs · Flows · Release).
- The public nav is unchanged: Home · Features · Pricing · About · Blog · Support · Docs, plus Start Free.

**Next (2.4.0, P0):** tab bar on the canonical screens, merge the duplicate screens behind one model, tap targets and headings, and make the deploy private.

**Answers**
- _(to fill in)_

---

## Parking Lot
- rio.build backlog B-1: add prototype catalog work for review, starting with the QuizHub Help Center spec (see NEXT-VERSION-RECOMMENDATIONS.md).
- rio.build backlog B-2: review front-end pages as sections, not only whole screens.
- Search across relationships, templates and help in the app header.
- Keyboard shortcuts in the app.
- Theme and language settings (Proposed in the registry).

## Already Decided (can be flipped)
- Everything listed under "Already Decided in 2.2.0" still holds.
- 2.3.0 CPO calls (logged in `VALIDATION.md`): one app nav, Home = Party Dashboard, Privacy Center under Settings, role-aware links, mobile tabs, in-context help, journey IA, docs reviewer-only, follow-ups gate the bump, the settings registry governs values, verified trust claims only, and no support access grant.

## Waiting on Hermes
The 11 PM decisions are now ◌ Proposed values on **Studio → Settings** (see #3). Approve or change each there.
