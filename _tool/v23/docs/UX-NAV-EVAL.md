# UX, Nav and Usability Evaluation · AlignSynch Prototype 2.2.0 → 2.3.0

**Scope.** This covers every registered screen (222 in 2.2.0) at 1280 and 390, the review shell, and the docs site links. It is a rio.build-scoped change that affects AlignSynch. The method was an automated crawl with `tool/v23/audit.py` (Playwright: links, broken targets, dead ends, reachability from Home by clicking, overflow, tap targets, h1 count, nav labels, review badge), plus reading every nav source and walking both roles by hand. Severity is **High** (wrong data shown, broken trust rule or blocked task), **Medium** (lost or confused user, broken link) or **Low** (polish). Screen ids are the review ids. The before and after numbers are in `VALIDATION.md`, under "Nav and Usability Before and After".

**Verdict.** The features and the visual work are strong, but 2.2.0 had grown two apps in one. The canonical screens and the 2.2 screens had different sidebars, different homes, different settings areas and different headers, and 127 links went nowhere. 2.3.0 fixes the structure: one nav model, one home per role, role-aware links, and a shell IA by journey. It leaves the deeper merges (two create paths, mobile pattern on canonical screens) to 2.4.0 with specs.

## Findings

| # | Sev | Finding | Screens (examples) | 2.3.0 |
|---|---|---|---|---|
| F-01 | **High** | **Counterparty could reach billing by navigation.** The 2.2 Counterparty nav linked `help.html?role=counterparty`, but the page ignores the role and served Initiator Help, which has billing topics. Privacy Center, Notifications and Home links did the same. The canonical sidebar showed Payment to a Counterparty. | `dash-c`, `notif-c`, `prv-center-c`, `rd-live-c`, `app-myrel?role=counterparty` | ✓ Fixed. Role-aware doors (`-c` pages) everywhere, Payment hidden for the Counterparty, `help.json` has no billing for the Counterparty. Help-c scanned: no billing words. |
| F-02 | **High** | **Two navs that disagree (128 → 1 broken links).** The canonical sidebar was Dashboard (Start) · My Relationships · Templates · Chat · Payment. The 2.2 sidebar had a different order, a "Payment" link to `billing.html` and an account menu to `settings.html`. Neither file exists: 72 + 55 broken links across 56 screens. | every `v22/*` app page, `dash-i` | ✓ Fixed. One sidebar for both: Home · My Relationships · Templates · Chat · Payment (Initiator) with Settings and Help in the foot. |
| F-03 | **High** | **141 of 222 screens couldn't be reached by clicking from Home.** That covers the whole 2.2 world (dashboards, settings, privacy, help, notifications), so reviewers saw them only through the shell list. | `dash-i`, `set2-*`, `prv-*`, `sup-*`, `notif-*` | ◐ 141 → 75. The Initiator app is connected through Home, the account menu, the sidebar foot and the Sign In door. Of the 75 left, the Counterparty world (`join-*`, `dash-c`, `*-c`) starts from the invite email by design, and the rest are Studio, admin and design reference (shell only) or event states such as `bill-failed`, `auth-reset-expired` and `err-*` (see F-12 and 2.4 spec #16). |
| F-04 | Medium | **Two homes.** `app-start` (canonical "Start") and `dash-i` (Party Dashboard) both claimed to be home. | `app-start`, `dash-i`, `dash-c` | ✓ Home = Party Dashboard. `app-start` tagged Superseded. "Start" renamed "Home" in canonical crumbs and nav. |
| F-05 | Medium | **Duplicate areas.** Two settings areas (`app/settings.html` and `set2-*`), two create flows (classic and assisted wizard), and Templates in the 2.2 nav pointed at the Template Builder instead of the template library. | `set-account`, `set2-profile`, `wiz-s1`, `onb-assist-s1`, `tb-new` | ◐ Settings unified (set2 supersedes). Templates goes to the library. Create paths stay double → 2.4 spec #2, GRILL Q2. |
| F-06 | Medium | **Public Sign In opened a signed-in page.** Public "Sign In" went to `app/start.html`. "Use This Template" on the public template page went straight into the wizard without an account. | `pub-pricing`, `pub-templates`, `pub-template-page`, `site/*` | ✓ Sign In → `auth-sign-in`. Use This Template → `onb-modal`. |
| F-07 | Medium | **No mobile nav pattern.** 2.2 screens used a hamburger only. Getting back to Home or Chat took two taps and a drawer. | all app screens at 390 | ◐ Bottom tab bar (Home · Relationships · Chat · More) on the 2.3 app screens. Canonical screens keep the drawer → 2.4 spec #1, GRILL Q6. |
| F-08 | Medium | **Relationship detail tabs scroll away on mobile** and differ by state without saying why. | `rd-live-i`, `rd-live-c`, `rd-trial-payment` | ◌ Open → 2.4 spec #10. |
| F-09 | Medium | **Tap targets under 44px at 390:** 22 screens have 10 or more. Admin spec suggest screens had about 190 each, then Template Builder about 20 and the answer scale 18. | `adm-spec-suggest*`, `tb-*`, `as-answer`, `set2-notifications` | ◌ Open → 2.4 spec #3. Admin is internal; `as-answer` is member-facing and first. |
| F-10 | Low | **Headings.** No h1 on wizard Stage 1–5, `wiz-s5-plan`, `wiz-from-mt`, `wiz-edit-invited` and `touch-og`. Two h1s on `join-s1…s3`, `join-decline`, `pay-billing`, `pay-c` and `adm-spec-empty`. | as listed | ◌ Open → 2.4 spec #3. |
| F-11 | Low | **Review badge wrong on join-decline:** it read `join-s1`, because the decline state lost its hash. | `join-decline` | ✓ Fixed (hash kept on load; decline writes `#decline`). |
| F-12 | Low | **Orphans.** 36 screens had no inbound link, for example `auth-forgot-sent`, `auth-reset-expired`, `bill-failed`, `bill-final`, `bill-winback`, `err-*`, `tpl-not-found*` and `notif-empty`. Most are reached from an email or an error. | as listed | ◐ Emails now name the screen they open (`emails.json.opens`, Email Studio button). Error states stay shell-only by nature. |
| F-13 | Low | **Shell IA.** A flat 222-item list with groups named after build history ("v2.2 Additions"), no way to see approval progress per area, and the version picker hard-coded in Studio. | `index.html`, `st-review` | ✓ Two sections, 17 journey groups that fold, approval counts, New and Superseded tags, modes bar. The Review Hub reads versions from `workspace.json`. |
| F-14 | Low | **Docs disconnected.** Screens didn't link to their spec or guides, guides didn't link back, and members and reviewers shared one Help idea. | all | ✓ Item #1: docs-map (reviewer-only), help.json (members), Docs index, follow-ups and gate. |
| F-15 | Low | **Email footers linked `#`** for Email Settings, Privacy Center and Help. | all 30 `em-*` | ✓ Production URLs. |
| F-16 | Low | **Docs site Title Case:** "If a Draft Cant Be Created", "Set Up Details Settings and Aspects" (punctuation lost). | as2designui nav | ◌ Outside this repo → 2.4 spec #6. |
| F-17 | Low | **Trust copy promised unconfirmed things:** encryption at rest and staff-access logging. | `pub-trust`, `prv-center*` | ✓ Verified claims only (PM-11). |
| F-18 | Low | **version.json named the wrong repo** (`rio.build-as2web`) and said "not deployed". | `st-release` | ✓ `riolabs-ai/rio-build-as2web`, live. |

## What Works and Was Kept
- The apricot-to-sage scale with icon plus word reads clearly in every state, and no red was found in any render.
- Billing stays Initiator-only on every Counterparty screen and email (machine scan in VALIDATION).
- The public nav (Home · Features · Pricing · About · Blog · Support · Docs + Start Free) was right and is unchanged.
- No horizontal overflow at 390 on any screen.

## Design Rules Applied in 2.3.0
1. **Five jobs in the main nav, two in the foot.** Home, Relationships, Templates, Chat and Payment are what members do. Settings and Help are where they go when stuck.
2. **Every shared link is role-aware.** If a link can be clicked by both roles, it has a Counterparty target.
3. **One home per role.** It answers "what's my next step" first.
4. **Mobile gets thumb nav.** Bottom tabs for the top three jobs, plus More.
5. **Help is in context.** A ? on every app page, from `help.json`. Build docs are for reviewers only.
6. **The shell is organised by journey, not by build history.**
