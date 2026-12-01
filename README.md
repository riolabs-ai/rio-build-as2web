# AlignSynch v2 · Unified Prototype (for stakeholder review) · v2.3.0

One clickable mockup of every v2 screen and state, built from the newest canonical HTML in `project-spec`. Until stakeholders approve it, this prototype is the source of truth. The live app (alignsynch.com) is a baseline only, and no more app code gets written until the prototype is agreed.

## Open It
From this folder:

```sh
cd ~/local/alignsynch/project-spec/spec-prototype-v2-unified
python3 -m http.server 4330 --bind 127.0.0.1
# then open http://127.0.0.1:4330/
```

Everything is static: HTML, one shared token sheet, and small vanilla JS. Tailwind 3.4.17 and the Inter font are vendored, so it works offline. The website pages still ask Google Fonts for Inter Tight and Instrument Serif and fall back to system fonts when offline. Open it over http rather than `file://`: the shell reads each screen's address inside the frame, and browsers block that on `file://`.

## The Shell (`index.html`)
- **Left list (2.3.0):** grouped by journey in two sections. **Product Screens:** Website, Get Started · Initiator, Sign In and Account Access, Join · Counterparty, Home and Relationships, Relationship Detail, Answer and Align, Chat, Templates, Payment · Initiator Only, Settings, Privacy and Data, Help and Support, System States, Lifecycle Emails. **Build and Review:** Studio, Admin and Project Spec, Design Reference. Groups fold; the current one stays open. Each shows a count (✓ approved by both / total). Tags read New, Superseded or the fidelity. Search opens every group.
- **Modes:** Review Hub · Settings · Docs · Flows · Release, above the search.
- **Spec and Docs strip (reviewers only):** under each screen title, its guides on the docs site, its flow, the settings it uses and any open decision (from `config/docs-map.json`).
- **State switcher:**
  - **Role:** Initiator or Counterparty.
  - **Relationship State:** Draft, Invite Sent, Joined, Waiting on Answers, Live, Trial (Payment Tab), Trial Ended, Extra Week, or Paused (After Extra Week).
  - **Data:** Populated or Empty.
  - Controls a screen doesn't support are greyed out. If a combination doesn't exist (for example, a Counterparty on a Draft), the shell explains why and shows the nearest real screen.
- **Viewport:** 390 or 1280 (a phone-width shell starts at 390, and the controls fold under **Role, State and Viewport ▾**). The frame scales down to fit, and its layout width stays exact.
- **Prev and Next (or the `[` and `]` keys):** step through every screen in order. **Open Alone** opens the bare screen in a new tab.
- **Deep links:** `index.html#/<screen-id>?vp=390`, for example `#/rd-trial-ended-c?vp=390`.
- **Clicking inside a screen works.** The prototype's own links, tabs, menus, dialogs and toasts are live, and the header follows you as you move.

## Client, Project and Version
The **Client → Project → Version** selects at the top of the left list come from `config/workspace.json`.
- **AlignSynch → alignsynch-web → 2.0.0** is the spec baseline (92 states). **2.2.0** is the baseline plus the new work. **2.3.0** (the default) adds one app nav, the journey IA, scoped settings and docs folding. The list, Prev/Next and the counts follow the version you pick. Deep links can carry it: `#/bill-trial?vp=390&v=2.2.0`.
- **RioLabs** (rio.build, rio.stack, rio.vault, rio.flow · 1.0) is a mocked placeholder. It shows an empty state only.
- The current version is read from **`config/version.json`**, the one place it lives.

## Review
Every screen shows a small **Review** badge in the bottom-right corner with its stable id (such as `rd-invited`) and its review status. Click it, or the **Review** button in the toolbar, to open the review panel beside the screen.
- **Sign in:** pick Jaden Black or Walt Johnson and enter your 4-digit review PIN. PINs are shared out of band and are never written in any file, page or screenshot. The repo stores only a salted SHA-256 of each PIN in `config/reviewers.json`.
- **⚠ The PIN gate is a convenience, not security.** This repo and its Vercel deploy are public (protection off) and everything runs in the browser, so anyone can read the files or edit their own browser storage. Use it to label who said what, not to protect anything.
- **Per screen, per version:** 💬 Comment, ✎ Request Changes or ✓ Approve, with a note. Notes can be marked Resolved. Status reads as an icon plus a word: ◌ Not Reviewed, 💬 Commented, ✎ Changes Requested, ◐ Approved by 1 of 2, ✓ Approved.
- **Where it's saved:** this browser's localStorage (`as.review.v1`). **Studio → Review Hub** shows every screen's status, exports your review as `review-<version>-<reviewer>-<date>.json`, imports files, and pools the committed files listed in `reviews/<version>/index.json`.
- Commit exports under `reviews/<version>/`. See `RELEASE-LOOP.md`.

The ids live in `assets/screens.js` and `config/screens.json`. Don't renumber them: reviews key on them.

## Studio (`studio/`)
| Page | What |
|---|---|
| `studio/review.html` | Review Hub: status of every screen, open change requests, export, import and pool, plus Doc Follow-Ups and the Release Gate (2.3.0) |
| `studio/settings-system.html`, `-account`, `-user`, `-relationship` | Settings dashboards per scope (2.3.0). Every setting with its value, default, range, status (◌ Proposed, ✓ Approved, 🔒 Locked), rationale and sources. Approve or propose a value inline; it lands in your review export as `setting:<key>`. Filter to the 11 Hermes decisions |
| `studio/docs.html` | Docs index (2.3.0): every guide, reference page and flow with the screens it describes, and the member screens with no guide yet |
| `studio/tokens.html` | Token registry at three levels (global, system, user). Edit with a live preview, save overrides in this browser, export or import JSON. Values governed by `config/settings.json` are overlaid at runtime |
| `studio/flows.html`, `studio/flow.html?id=…` | Ten SOP flows (Create New Relationship, sign-up, invite and join, trial, renewal, dunning, cancel and win-back, export, deletion). Diagram, steps, a click-through simulator, config you can change and export, and acceptance tests |
| `studio/emails.html` | All 30 emails at 600 and 375, with subject, preheader, audience and trigger |
| `studio/touchpoints.html` | Design Spec v2.0 coverage across every touchpoint |
| `studio/release.html` | Current version, deploy target, the release gate and the changelog |

## Data (Plain JSON, Versionable)
| Path | What |
|---|---|
| `config/version.json` | The version the UI shows, the baseline, the next patch and the deploy target |
| `config/workspace.json` | Client, project and version tree |
| `config/reviewers.json` | Reviewer names with salted PIN hashes (convenience only) |
| `config/screens.json` | The screen registry |
| `config/settings.json`, `settings.schema.json` | Scoped settings registry (2.3.0): 52 settings across system, account, user and relationship scopes. The app overlays these values on the tokens at runtime |
| `config/docs-map.json` | Reviewer-only: each screen → spec, guides, flows, emails, settings, decisions; each doc → screens |
| `config/help.json` | End-user in-context help per app screen (Help for This Page). Never build docs; never billing for the Counterparty |
| `config/nav.json` | The app nav model as data (sections, role targets, mobile tabs) |
| `config/release-gate.json` | The doc follow-up rule that gates a version bump |
| `tokens/global.json`, `system.json`, `user.json`, `registry.schema.json` | Token registry. Resolution: your browser overrides → user → system → global. Syntax `{{key}}` or `{{key|upper}}` (also `lower`, `title`, `initials`) |
| `schema/relationship-template.schema.json`, `template-presets.json` | Template Builder schema (defaults, enums, placeholders, best-practice hints) and presets |
| `flows/*.json`, `flows/diagrams/*.svg`, `*.mmd`, `flow.schema.json` | SOP flows and their diagrams |
| `emails/*.html`, `emails/emails.json` | Full HTML emails (table layout, inline styles, no scripts) |
| `reviews/<version>/` | Committed review exports and their `index.json` |

## Release Loop
Review → export → commit → settings → apply → close doc follow-ups → bump → push. There is no build step: edit the static files directly. The deploy target is `riolabs-ai/rio-build-as2web` on Vercel (https://rio-build-as2web.vercel.app), served as static files from the repo root with deployment protection off, so it is public. A push to main deploys. See `RELEASE-LOOP.md` and `CHANGELOG.md`. The onboarding walk-through is in `ONBOARDING-EVAL.md`; the 2.3 UX, nav and usability evaluation is in `UX-NAV-EVAL.md`; 2.4.0 specs are in `NEXT-VERSION-RECOMMENDATIONS.md`; open questions for Jaden are in `GRILL.md`.

## Folders
| Path | What |
|---|---|
| `_tool/` | Box-side generator, QA, inventory and manifest scripts (box paths; reference copy, not needed for the release loop) |
| `index.html`, `assets/` | Shell, screen registry (`screens.js`), review badge (`review.js`), review store and panel (`review-store.js`, `review-panel.js`) |
| `v22/` | Screens added in 2.2.0 (account lifecycle, onboarding, dashboards, settings, privacy, billing, system states, help, Template Builder), plus `kit.js` and `builder.js` |
| `studio/` | Review Hub, Token, Flow and Email Studios, touchpoints and release pages |
| `app/` | Canonical v2 prototype screens (from `spec-design-v2-prototype`) with shared `assets/tokens.css` (bundle 09 tokens), `tw-config.js`, `proto.js` |
| `admin-spec/` | Bundle 13 Admin Project Spec screens s01–s05 |
| `site/` | Public website v2 (Home hi-fi; other pages are wireframes) |
| `shots/` | 1280 and 390 screenshots of every screen, `contact-sheet.png` (all), `contact-sheet-2.2.0.png`, `contact-sheet-2.3.0.png`, and `_shell-*.png` shell states |
| `INVENTORY.csv` | Every HTML mockup found on prodesk, with its kind, canonical flag, superseded-by and issues |
| `VALIDATION.md` | Rule checks, fixes applied, decided copy calls, gaps and decisions needed |
| `MANIFEST.md` | Every file in this folder with its size and sha256, checked against disk |

## Rebuild (Box Only, Optional)
2.2.0 and 2.3.0 were generated on the box (`/workspace/alignsynch/work/unified/tool/`: `build.py`, `v22/build22.py`, `v23/build23.py`, `v23/audit.py`, `qa.py`, `lint22.py`, `inventory.py`, `validation.py`, `sheet.py`, `manifest.py`). It copies the canonical sources, applies the logged fixes (`fix()` fails loudly if a source changed under it), writes the 2.2.0 files, re-runs Playwright QA and the static lint, and rewrites this folder. Source folders are never modified. From here on, the release loop edits the static files directly; the generator is not required.
