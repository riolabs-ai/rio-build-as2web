# Onboarding Evaluation · 2.2.0

A walk through the onboarding path as a new Initiator (Marcus) and the Counterparty he invites (Elena). Each step lists the screen ids, what works, the friction left, and what 2.2.0 changed. Scores are a CPO heuristic from 1 to 5 (clarity, effort, trust). They aren't user research.

| # | Step | Screens | Score |
|---|---|---|---|
| 1 | Listing: the public template catalog | `pub-templates`, `tpl-library` | 4 |
| 2 | Details: one template's page | `pub-template-page`, `tpl-in-app`, `tpl-not-found`, `tpl-not-found-pub` | 4 |
| 3 | Modal: "Use This Template" | `onb-modal` | 4 |
| 4 | Account: sign up, verify, member onboarding | `auth-sign-up`, `auth-verify`, `auth-verified`, `onb-member` | 4 |
| 5 | Assisted wizard: Stages 1–5, Stage 6 locked | `onb-assist-s1` … `onb-assist-s5` | 4 |
| 6 | Counterparty join and consent | `join-s1` … `join-s3`, `prv-consent`, `dash-c-first` | 4 |
| 7 | Party dashboards and admin | `dash-i-first`, `dash-i`, `dash-c`, `dash-admin`, `notif` | 4 |
| 8 | Subscription lifecycle (Initiator only) | `bill-trial` … `bill-reactivated`, `rd-live-card` | 4 |
| 9 | Help and Support (CSX) | `sup-help`, `sup-article`, `sup-contact`, `sup-sent` (and `-c`) | 4 |

## 1. Listing
- **Works:** cards show the two roles, the Aspect count and the answer time. "Start Free" is the one CTA.
- **Friction:** the catalog has no "Not sure where to start?" helper for first-time visitors.
- **Next:** add a two-question picker (who is it with, what's hard) that filters the list. Logged as a UX idea, not built.

## 2. Details
- **Works:** the page says the 7 days start when the other person accepts and lists every Aspect with its question.
- **2.2.0:** template-not-found now has a real page ("We couldn't find that template.") with a way back to the catalog, in app and public.

## 3. Modal
- **Works:** three quick answers (their first name, the two roles, a relationship name with ready-made suggestions), then two choices: **Set Up Myself** or **Continue With the Assistant**. The privacy line sits above the buttons.
- **CPO call:** the modal never asks for an email. Account creation waits until the person has something to save.

## 4. Account
- **Works:** sign-up asks for name, email and password only, says "No card needed", and keeps Product News off by default. Reset Password has a strength meter on the apricot-to-sage scale. Confirm Your Email lets the person keep setting up ("we hold invites until you confirm"). Member onboarding asks who they want to align with and suggests templates, and can be skipped.
- **CPO calls:** the sign-in error is neutral ("That Didn't Match. Check the email and password…") and never says whether an account exists. "Email Me a Sign-In Link" sits beside the password on both sign-up and sign-in.
- **Friction:** three screens before the wizard. Acceptable because each one saves something and two can be skipped.

## 5. Assisted Wizard
- **Works:** a six-stage stepper with Stage 6 (Align) locked and labelled, with Save and Exit at every stage. An assistant panel explains each stage, and Stage 5 lists what Elena will see and what she never sees (other relationships, payment, answers before she finishes).
- **CPO call:** Stage 5's button reads **"Send Invite"**, with "Your 7-day free trial starts when Elena accepts. Then $9.99 a month, only if you add a card." beside it. The trial starts on accept, so a "Start Trial" label would be wrong.
- **Friction:** Aspect titles come from the template; the help line "This name comes from the template and can't be changed here." now explains why.

## 6. Counterparty Join
- **Works:** Elena sees who invited her, what's sealed, and a consent step where optional consents are off by default. She never sees price, trial, card or billing (checked by QA on every Counterparty screen and email).
- **Open (PM):** how long an invite stays valid (placeholder 14 days, `invite.expiry_days`).

## 7. Dashboards and Admin
- **Works:** first-visit states tell each person the one next thing to do. The Initiator's dashboard shows where the relationship is in the six stages; the Counterparty's says "Only the two of you are in this relationship." Relationship Admin keeps rename, pause, reminders and members in one place.
- **2.2.0:** Assessment Locked shows the Opinions Locked chip and a disabled "Assessment Paused" button.

## 8. Subscription Lifecycle
- **Works:** one plan (Basic, $9.99 a month, one relationship). A single timeline runs Trial → Extra Week → Card Added → Renewal, with failed payment, final notice, cancel, win-back and reactivate. Payment problems use amber, not red, with an icon plus a word.
- **CPO calls:** cancelling keeps the answers ("Nothing was deleted. Everything you both answered is saved.") and Elena isn't told. Win-back is one email with no discount. A Counterparty who opens a billing link gets a neutral page.
- **Open (PM):** retry days (placeholder days 2 and 5, pause on day 7), and whether a win-back offer exists.

## 9. Help and Support
- **Works:** both roles have the Help Center, an article, a contact form and a sent state. The Counterparty versions have no billing topics.

## Overall
The path is complete end to end at both widths, and every step has a next action. The biggest remaining risk is the step count before the first invite (about eight screens). The prototype already lets the Initiator keep setting up before confirming their email and holds the invite until they confirm. Whether a held invite should go out automatically on confirm, or wait for a second press, is a PM call, logged as open.
