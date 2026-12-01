# GRILL · Questions for Jaden (2.3.0 → 2.4.0)

Each question has options and my pick (★). 2.3.0 already ships my pick wherever a build was needed, so answering "go with the pick" changes nothing. Answer by number, for example "Q3 B". Settings questions can also be answered on **Studio → Settings**.

**Q1. One home per role.** 2.3.0 makes the Party Dashboard (`dash-i`, `dash-c`) Home and tags the old Start page (`app-start`) Superseded.
- ★ **A. Dashboard is Home; retire Start in 2.4.** One "what's next" page per role. Start's useful parts (Create Relationship, recent relationships) are already on the dashboard.
- B. Keep both: Start for brand-new Initiators, dashboard after the first relationship.
- C. Merge them into a new page.

**Q2. Two ways to create a relationship.** The classic wizard (`wiz-s1…s5`) and the assisted wizard (`onb-assist-s1…s5`) both exist.
- ★ **A. Keep one engine with two entry modes.** The assisted path is the default for first-timers; the classic wizard is "Skip to the Full Form". 2.4 merges the screens behind one Stage 1–6 model.
- B. Keep both as they are.
- C. Assisted only.

**Q3. Where member docs live.** Guides are on as2designui.vercel.app today; 2.3.0 maps them to screens (`config/docs-map.json`) and gives members in-context help only.
- ★ **A. Keep the docs site, and feed it `docs-map.json`** so every guide shows "Screens this describes" and the prototype links back. Fix its Title Case problems ("If a Draft Cant Be Created", "Set Up Details Settings and Aspects").
- B. Move the docs into this repo as static pages.
- C. Help Center inside the app only; no public docs site.

**Q4. Who closes doc follow-ups?** Each approved change opens five (decision, requirement, help, changelog, dev notes).
- ★ **A. Grok Bot (as CPO) drafts all five; the approving reviewer ticks them.** You and Walt stay in charge of what ships without writing docs.
- B. Whoever approved the change writes them.
- C. Hermes (PM) owns them.

**Q5. A copy-only exception to the gate?** Today every approved change gates the bump.
- ★ **A. Yes, for copy-only edits with no new behaviour: Changelog Line is the only follow-up.** Keeps typo fixes from blocking a release.
- B. No exceptions.
- C. Exceptions decided per release.

**Q6. Bottom tab bar on every mobile app screen.** 2.3.0 has it on the 2.2-added screens; the canonical `app/` screens keep the drawer.
- ★ **A. Yes, everywhere in 2.4 (Home · Relationships · Chat · More).** One mobile pattern.
- B. Drawer everywhere (drop the tab bar).
- C. Tab bar only on Home and Relationships.

**Q7. Support access to an account.** 2.3.0 drops the "let support view my account" consent (PM-12) and says support never opens relationships or answers.
- ★ **A. Drop it for launch.** Fewer promises to keep; screen-share or an export covers real support cases. Revisit when there is a support team and an audit log.
- B. Build it as a time-boxed, logged grant the member can revoke.

**Q8. Failed payment window.** 2.3.0 proposes smart retries over 14 days with a final notice on day 10, then pause (PM-6). 2.2.0 had fixed retries on days 2 and 5 and a pause on day 7.
- ★ **A. 14 days, smart retries (processor default; recovers more cards).** Pause never deletes anything, and the Counterparty only sees "Paused".
- B. Keep 7 days.
- C. 21 days.

**Q9. Who can approve a setting?** Settings carry an owner: PM (the 11 Hermes decisions and product rules) or CPO (UX defaults).
- ★ **A. Both reviewers approve every setting; PM-owned ones also need Hermes's note before 🔒 Locked.** The review export already records who approved.
- B. Hermes alone for PM settings; reviewers alone for the rest.
- C. Jaden alone.

**Q10. Make the deploy repo private again?** `riolabs-ai/rio-build-as2web` and its Vercel deploy are public, and the PIN gate is a convenience only.
- ★ **A. Yes: private repo plus Vercel deployment protection with a shareable bypass link for Walt.**
- B. Keep it public until launch.
