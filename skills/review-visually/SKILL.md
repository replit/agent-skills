---
name: review-visually
description: Generate a self-contained HTML visual walkthrough saved in .scratch/ and presented to the user explaining what changed in a branch or PR with TL;DR, before/after inline SVG diagrams, flow visuals, and verification evidence. Use to help human reviewers understand complex or architectural diffs quickly. Not for line-by-line diff critique (use code-review) or merge-gate checks (use merge-readiness).
---

# Review Visually

Produce a single, self-contained HTML walkthrough of a branch or pull request—combining a clear summary, inline SVG before/after and flow diagrams, and verification evidence—so human reviewers grasp the change in minutes.

## Operating Rules

- **Separate technical findings from HTML rendering.** Complete your factual analysis of the diff, risks, and verification evidence *first* in plain notes before writing any HTML. Visual layout choices must never soften, omit, or alter technical findings or open risks.
- **Self-contained output in `.scratch/`.** Before writing under `.scratch/`, check whether `.scratch/` is in `.gitignore`; if missing, warn the user and offer to add it (with their approval). Save the walkthrough to `.scratch/reviews/<branch-or-pr-slug>.html` with inline CSS and inline SVGs (no external CDN scripts, no broken local asset links) so it renders reliably anywhere. Note that `.scratch/` is single-session scratch and does not survive a sandbox reset. Always present the generated HTML file as a user-facing asset (and summarize the key findings inline) rather than only printing a local sandbox path, which is not clickable in Replit chat.
- **SVG layout & overflow guardrails.** Keep every inline SVG crisp and readable:
  - Always set an explicit `viewBox="0 0 <width> <height>"`, `width="100%"`, and `role="img"` with an `aria-label`.
  - Wrap each SVG in a responsive container with `overflow-x: auto` so wide diagrams never clip text.
  - Limit each diagram to 6–10 nodes with generous padding (at least 16px inside boxes), short 1–3 word labels, and explicit `<tspan>` line wraps rather than letting long text overflow box edges.
  - Use high-contrast text (`#0F172A` on light fills, `#FFFFFF` on dark fills) and clean orthogonal or gentle curved connectors.
- **Use the bundled template as a starting point.** A clean starter HTML skeleton is available at `references/template.html` relative to this skill directory; adapt its sections to fit the actual diff.

## Workflow

### 1. Analyze the Change First (Plain-Text Pass)

Before touching HTML:
1. Run `git diff <base>...HEAD --stat` and read the key changed files and linked ticket/Change Contract.
2. Write down the factual outline:
   - **TL;DR:** 2–3 sentences explaining what changed, why, and the overall review verdict/readiness.
   - **Before vs. After:** How the data flow, module boundary, or user journey worked before vs. now.
   - **Key Files Changed:** Grouped by subsystem (not a raw file dump), highlighting the highest-risk files for human attention.
   - **Verification Evidence:** Exact test/lint commands run and observed pass/fail/unrun status (never invent passing checks).
   - **Open Risks & Reviewer Focus:** Specific questions or tricky areas a human reviewer should inspect closely.

### 2. Design Focused Inline SVG Diagrams

Include 1–2 purpose-built inline SVGs that genuinely clarify the diff:
- **Before / After Architecture or Boundary Diagram:** Side-by-side panels highlighting added components (green/blue accent), modified components (amber accent), and removed paths (muted/dashed).
- **Request / Data / State Flow Diagram:** Step-by-step flow showing inputs, validation, persistence, and error paths.

### 3. Render, Visually Check & Present

1. Build `.scratch/reviews/<slug>.html` using the structure from `references/template.html` (or inline the equivalent clean layout if the reference file is not present).
2. Confirm the file is valid, self-contained HTML with no external dependencies and no sensitive secrets or internal-only links.
3. **Verify SVG rendering:** Whenever Playwright or headless Chromium is available in the sandbox, render the generated HTML to a quick screenshot and inspect it to confirm no SVG labels clip, overlap arrows, or spill outside boxes. Fall back to manual coordinate verification only when no headless browser is available.
4. Present the HTML file as a user-facing file asset (never just a raw local `.scratch/` path) and give a 3–4 sentence plain-text summary in chat covering the TL;DR, top reviewer focus areas, and verification status.
