# AlignSynch v2 · Unified Prototype (for stakeholder review) · v2.2.0

This is a RioLabs-owned rio.build workspace for the AlignSynch alignsynch-web v2 prototype spec. It is a per-project client deliverable, handed off as a bundle once final. The working source of truth on prodesk is `project-spec/spec-prototype-v2-unified`.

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
- **Left list:** every screen, grouped. Public Website, Sign-Up and Create Wizard, Counterparty Join, Start and My Relationships, Templates, Relationship Detail, Assessment and Align, Chat, Account, Payment and Settings, Admin (including the bundle 13 Project Spec), and Design System (Reference). Type in the search box to filter by id, title or source file.
- **State switcher:**
  - **Role:** Initiator or Counterparty.
  - **Relationship State:** Draft, Invite Sent, Joined, Waiting on Answers, Live, Trial (Payment Tab), Trial Ended, Extra Week, or Paused (After Extra Week).
  - **Data:** Populated or Empty.
  - Controls a screen doesn't support are greyed out. If a combination doesn't exist (for example, a Counterparty on a Draft), the shell explains why and shows the nearest real screen.
- **Viewport:** 390 or 1280. The frame scales down to fit, and its layout width stays exact.
- **Prev and Next (or the `[` and `]` keys):** step through every screen in order. **Open Alone** opens the bare screen in a new tab.
- **Deep links:** `index.html#/<screen-id>?vp=390`, for example `#/rd-trial-ended-c?vp=390`.
- **Clicking inside a screen works.** The prototype's own links, tabs, menus, dialogs and toasts are live, and the header follows you as you move.

## Client, Project and Version
The **Client → Project → Version** selects at the top of the left list come from `config/workspace.json`.
- **AlignSynch → alignsynch-web → 2.0.0** is the spec baseline (92 states). **2.2.0** is the baseline plus the new work (it replaces the planned 2.3.0). The list, Prev/Next and the counts follow the version you pick. Deep links can carry it: `#/bill-trial?vp=390&v=2.2.0`.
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
| `studio/review.html` | Review Hub: status of every screen, open change requests, export, import and pool |
| `studio/tokens.html` | Token registry at three levels (global, system, user). Edit with a live preview, save overrides in this browser, export or import JSON. Tokens marked PM-open are locked until decided |
| `studio/flows.html`, `studio/flow.html?id=…` | Ten SOP flows (Create New Relationship, sign-up, invite and join, trial, renewal, dunning, cancel and win-back, export, deletion). Diagram, steps, a click-through simulator, config you can change and export, and acceptance tests |
| `studio/emails.html` | All 30 emails at 600 and 375, with subject, preheader, audience and trigger |
| `studio/touchpoints.html` | Design Spec v2.0 coverage across every touchpoint |
| `studio/release.html` | Current version, deploy target and the changelog |

## Data (Plain JSON, Versionable)
| Path | What |
|---|---|
| `config/version.json` | The version the UI shows, the baseline, the next patch and the deploy target |
| `config/workspace.json` | Client, project and version tree |
| `config/reviewers.json` | Reviewer names with salted PIN hashes (convenience only) |
| `config/screens.json` | The screen registry |
| `tokens/global.json`, `system.json`, `user.json`, `registry.schema.json` | Token registry. Resolution: your browser overrides → user → system → global. Syntax `{{key}}` or `{{key|upper}}` (also `lower`, `title`, `initials`) |
| `schema/relationship-template.schema.json`, `template-presets.json` | Template Builder schema (defaults, enums, placeholders, best-practice hints) and presets |
| `flows/*.json`, `flows/diagrams/*.svg`, `*.mmd`, `flow.schema.json` | SOP flows and their diagrams |
| `emails/*.html`, `emails/emails.json` | Full HTML emails (table layout, inline styles, no scripts) |
| `reviews/<version>/` | Committed review exports and their `index.json` |

## Release Loop
Review → export → commit → apply → bump patch → push to deploy. There is no build step: edit the static files directly. The deploy target is `riolabs-ai/rio.build-as2web` on Vercel, served as static files from the repo root with deployment protection off, so it is public (not deployed yet). See `RELEASE-LOOP.md` and `CHANGELOG.md`. The onboarding walk-through is in `ONBOARDING-EVAL.md`.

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
| `shots/` | 1280 and 390 screenshots of key screens, plus `contact-sheet.png` |
| `INVENTORY.csv` | Every HTML mockup found on prodesk, with its kind, canonical flag, superseded-by and issues |
| `VALIDATION.md` | Rule checks, fixes applied, decided copy calls, gaps and decisions needed |
| `MANIFEST.md` | Every file in this folder with its size and sha256, checked against disk |

## Rebuild (Box Only, Optional)
2.2.0 was generated on the box (`/workspace/alignsynch/work/unified/tool/`: `build.py`, `v22/build22.py`, `qa.py`, `lint22.py`, `inventory.py`, `validation.py`, `sheet.py`, `manifest.py`). It copies the canonical sources, applies the logged fixes (`fix()` fails loudly if a source changed under it), writes the 2.2.0 files, re-runs Playwright QA and the static lint, and rewrites this folder. Source folders are never modified. From here on, the release loop edits the static files directly; the generator is not required.
