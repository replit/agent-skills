---
name: capture-ui-screenshots
description: Capture real browser screenshots of UI changes running in a Replit preview or local sandbox, optionally highlight changed areas with the bundled annotate.py script, and guide the user on embedding them in a PR description. Use when documenting visual or frontend changes for human reviewers. Not for generating HTML code walkthroughs (use review-visually) or full functional QA (use verify-change).
---

# Capture UI Screenshots

Capture crisp, reproducible screenshots of real UI changes running in Replit, optionally add clean callout highlights with the bundled annotation script, and prepare them for human PR review.

## Operating Rules

- **Capture real rendered UI.** Start the app in the Replit project or sandbox and screenshot actual browser output (e.g., via Playwright, Puppeteer, or headless Chromium). Do not fabricate mockups when the real UI can be rendered.
- **Resolve the helper script relative to this skill directory.** The optional annotation script lives at `scripts/annotate.py` next to this `SKILL.md` file. Never hardcode an absolute path from another machine or repo.
- **Do not invent git CLI upload flags.** Neither `git` nor standard git-host CLIs provide a universal flag to upload binary images directly into PR descriptions. Save clean PNGs under `.scratch/screenshots/` (first checking whether `.scratch/` is in `.gitignore` and warning/offering to add it with user approval if missing; note `.scratch/` is single-session scratch that does not survive a sandbox reset), present each PNG as a user-facing file asset rather than only printing local sandbox paths (which are not clickable in chat), and give clear instructions for attaching them to the PR on their git host.
- **Keep screenshots clean and safe.** Use realistic non-sensitive test data. Mask or omit any personal data, tokens, or internal URLs before saving.

## Workflow

### 1. Start the App & Prepare States

1. Start the frontend/app server in the Replit project or sandbox and confirm the target route renders without console errors.
2. Identify the exact visual states reviewers need to see:
   - **Before vs. After** (when modifying existing UI, capture baseline first if practical, or note what changed)
   - Key states: default view, interactive/active state, empty or error state, and responsive viewports (e.g., desktop `1280x800` and mobile `390x844` when layout changed)

### 2. Capture Screenshots

Create `.scratch/screenshots/` (ensure `.scratch/` is gitignored) and capture screenshots at a fixed viewport so reviewers get consistent framing.

Using Playwright (if available in the project or sandbox) or headless Chromium:
```bash
mkdir -p .scratch/screenshots
# Example with Playwright CLI:
npx playwright screenshot --viewport-size=1280,800 "http://localhost:3000/target-route" .scratch/screenshots/after-desktop.png
```

Wait for network/fonts/animations to settle before capturing (use `--wait-for-timeout` or a short Playwright script waiting for the key DOM element). Inspect each captured PNG visually to verify it is not blank, clipped, or stuck on a loading spinner.

### 3. Optional: Annotate Changed Regions

If highlighting specific changed areas helps reviewers immediately spot what moved, compute exact pixel bounds from the rendered DOM rather than eyeballing coordinates—for example, call `element.getBoundingClientRect()` (or `locator.boundingBox()` in Playwright) at the same viewport and scroll position used for the screenshot, then pass those coordinates to the bundled `scripts/annotate.py` located relative to this skill directory:

```bash
python3 <skill-dir>/scripts/annotate.py \
  --input .scratch/screenshots/after-desktop.png \
  --output .scratch/screenshots/after-desktop-annotated.png \
  --box 40,120,620,260,"Updated filter bar" \
  --color "#E11D48"
```

- Pass `--box x1,y1,x2,y2[,label]` one or more times to draw numbered or labeled highlight boxes.
- If Pillow (`PIL`) is not installed, `annotate.py` exits gracefully with clear install guidance (`pip install pillow`); either install it in the sandbox or use the clean unannotated screenshot directly.

### 4. Present Screenshots & PR Embedding Guide

1. Present the final PNG files as user-facing file assets so the user can view and download them directly in chat (never print only a local `.scratch/` path, since local paths are not clickable in Replit chat).
2. Provide a ready-to-paste Markdown snippet for their PR description (GitHub, GitLab, or Bitbucket):

```markdown
### Visual Changes
| View | Screenshot |
| --- | --- |
| Desktop (`1280×800`) | *(drag and drop `after-desktop.png` here in the PR editor)* |
| Mobile (`390×844`) | *(drag and drop `after-mobile.png` here in the PR editor)* |
```

Remind the user to drag-and-drop or upload the saved PNGs from `.scratch/screenshots/` into their git host's PR description editor (and never commit `.scratch/` temporary screenshots into the git branch unless the repo intentionally stores visual regression baselines).
