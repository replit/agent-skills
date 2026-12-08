---
name: prototype
description: Build a fast, disposable prototype in a Replit preview or sandbox to validate one risky UX, interaction, or technical assumption before investing in production code. Use when hands-on feedback is faster than debating specs. Not for shipping production features (use implement-ticket) or non-interactive doc research (use technical-research).
---

# Prototype

Test one risky product, UX, or technical assumption quickly by building a disposable, previewable spike in Replit and collecting real feedback before writing production code.

## Operating Rules

- **Isolate throwaway work.** Never mix prototype code into a production branch or existing user-facing routes. Use a dedicated branch (e.g., `spike/<slug>`), a standalone HTML file under `.scratch/prototypes/`, or an isolated preview route. Before writing under `.scratch/`, check whether `.scratch/` is in `.gitignore`; if missing, warn the user and offer to add it (with their approval). Note that `.scratch/` is single-session scratch and does not survive a sandbox reset.
- **Name one primary assumption.** A prototype exists to answer a specific question (e.g., "Does this multi-step filter feel usable?" or "Can this streaming parser handle 50k rows smoothly?"). Skip auth, migrations, error edge cases, and polish that do not test that assumption.
- **Label mock data loudly.** Hardcoded fixtures, stubbed APIs, and simulated latencies must be clearly marked in code and visible in the UI (e.g., a subtle "Prototype — Mock Data" banner) so nobody mistakes a spike for a real integration.
- **Decide the fate explicitly.** Every prototype ends in one of two states: discarded (with lessons captured) or explicitly promoted into a clean production plan. Never let spike code quietly ship without cleanup.

## Workflow

### 1. Define the Assumption & Boundary

Confirm (or propose with defaults) in 3 lines:
- **Assumption to test:** What specific question must this prototype answer?
- **What is real vs. mocked:** Which interaction or computation is real, and what data/services are stubbed?
- **Format:** Choose the lightest Replit surface that proves the point:
  - Standalone self-contained HTML/JS/CSS page presented directly as a user-facing asset (no server required) for pure UX/layout tests
  - Live server preview when real project components or backend APIs are needed: in a **Replit Project**, use the project's built-in preview; in a **connected cloud sandbox**, bind to a configured sandbox preview endpoint (or present a self-contained HTML file directly if no preview endpoint is configured)

### 2. Build the Minimal Spike

1. Keep the implementation small and fast to iterate on.
2. Include realistic sample data that exercises the tricky cases (long labels, empty states, dense rows) rather than ideal toy strings.
3. Add a clear visual indicator when data or actions are simulated.
4. Start the preview server (or present the standalone HTML deliverable as a user-facing asset) and verify it renders cleanly with no console or runtime errors.

### 3. Walk the User Through Testing

Present the live preview or user-facing HTML asset (never just a raw local sandbox file path, which is not clickable in chat) with a short test guide:
- **Where to look / what to click:** 2–4 concrete interactions to try.
- **What is mocked:** So feedback focuses on the real assumption.
- **Decision prompt:** Ask what worked, what felt wrong, and whether to iterate once more, discard, or move to production planning.

### 4. Capture Takeaways & Clean Up

Once the user gives feedback:
1. Record a brief takeaway note in `.scratch/prototypes/<slug>-notes.md` (what was tested, what was learned, decision made).
2. If **discarding**, clean up temporary routes/branches as requested.
3. If **promoting to production**, do not copy-paste messy spike code blindly—turn the validated direction into a clean implementation plan (use `ticket-to-plan` or `change-contract` if installed, or outline the production files, real data wiring, and tests directly) and build it cleanly on a fresh feature branch.
