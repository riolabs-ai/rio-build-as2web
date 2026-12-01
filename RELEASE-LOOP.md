# Release Loop

Short and fast on purpose: static HTML, CSS and JS plus JSON. No build step, no framework, no npm. Any edit you make to a file here is the release.

1. **Review.** Open the prototype, pick the version under **Version**, and click **Review**. Sign in with your PIN, then Comment, Request Changes or Approve on each screen. Your notes stay in this browser.
2. **Export.** Open **Studio → Review Hub** and click **Export My Review JSON**. You get `review-<version>-<reviewer>-<date>.json`.
3. **Commit.** Put that file in `reviews/<version>/`, add its name to `reviews/<version>/index.json` under `files`, and commit. The Review Hub's **Pool Committed Reviews** button merges every committed file, so both reviewers see one picture.
4. **Settings.** For a timing, limit or other value, approve or propose it on **Studio → Settings** for its scope instead of editing pages. The approved file comes from **Download settings.json (Approvals Applied)**; commit it to `config/settings.json`.
5. **Apply.** Make the requested changes directly in the static files (`v22/*.html`, `studio/*`, `tokens/*.json`, `flows/*.json`, `emails/*.html`). Mark each note Resolved in the panel and export again.
6. **Close the doc follow-ups (2.3.0 gate).** Every change both reviewers approved, after a change request, plus every approved setting, opens five follow-ups: Decision Record (`VALIDATION.md`), Requirement (the spec file, or `config/settings.json`), User Help (the docs site guides and `config/help.json`), Changelog Line, and Dev and Implementation Notes. Tick them in the Review Hub; they travel in the export. The Release Loop page shows **Bump Allowed** only when none are open (`config/release-gate.json`).
7. **Bump the patch.** In `config/version.json`, set `version` to the next patch (for example 2.3.0 → 2.3.1), set `next_patch`, and add the new version to `config/workspace.json`. Add a CHANGELOG entry that lists what changed and the review notes it answers. Create `reviews/<new version>/index.json` with `{"files": []}`.
8. **Push to deploy.** Push to `riolabs-ai/rio-build-as2web` main; it auto-deploys to https://rio-build-as2web.vercel.app. Vercel serves this folder as static files from the repo root (Framework Preset: Other, no build command, output directory: the root), so there is nothing to build. Deployment protection is off, so the deploy is public.

**Notes**
- Screen ids never change between versions; reviews key on them.
- The PIN gate is a convenience, not security. The repo and the deploy are public, so anyone can read the files. Never write a PIN into any file, page or screenshot, and share PINs out of band.
- `_tool/` holds the box-side Python generator that wrote 2.2.0 and 2.3.0 (`_tool/v23/` is the 2.3 step). You don't need it for the loop; it's kept for reference.
