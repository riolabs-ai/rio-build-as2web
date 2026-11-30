# Release Loop

Short and fast on purpose: static HTML, CSS and JS plus JSON. No build step, no framework, no npm. Any edit you make to a file here is the release.

1. **Review.** Open the prototype, pick the version under **Version**, and click **Review**. Sign in with your PIN, then Comment, Request Changes or Approve on each screen. Your notes stay in this browser.
2. **Export.** Open **Studio → Review Hub** and click **Export My Review JSON**. You get `review-<version>-<reviewer>-<date>.json`.
3. **Commit.** Put that file in `reviews/<version>/`, add its name to `reviews/<version>/index.json` under `files`, and commit. The Review Hub's **Pool Committed Reviews** button merges every committed file, so both reviewers see one picture.
4. **Apply.** Make the requested changes directly in the static files (`v22/*.html`, `studio/*`, `tokens/*.json`, `flows/*.json`, `emails/*.html`). Mark each note Resolved in the panel and export again.
5. **Bump the patch.** In `config/version.json`, set `version` to the next patch (for example 2.2.0 → 2.2.1), set `next_patch`, and add the new version to `config/workspace.json`. Add a CHANGELOG entry that lists what changed and the review notes it answers. Create `reviews/<new version>/index.json` with `{"files": []}`.
6. **Push to deploy.** Push to `riolabs-ai/rio.build-as2web`. Vercel serves this folder as static files from the repo root (Framework Preset: Other, no build command, output directory: the root), so there is nothing to build. Deployment protection is off, so the deploy is public.

**Notes**
- Screen ids never change between versions; reviews key on them.
- The PIN gate is a convenience, not security. The repo and the deploy are public, so anyone can read the files. Never write a PIN into any file, page or screenshot, and share PINs out of band.
- `_tool/` holds the box-side Python generator that wrote 2.2.0. You don't need it for the loop; it's kept for reference.
