---
name: implement-ticket
description: Execute a single scoped engineering ticket end to end in a Replit project or connected sandbox—from reading repo rules and confirming ambiguities to small commits, local verification, self-review, and opening a draft PR. Use for one well-scoped feature, bug fix, or refactor. Not for parallel multi-ticket work (use implement-parallel) or open-ended debugging without a clear fix (use diagnose-bug).
---

# Implement Ticket

Deliver a single, well-scoped engineering ticket cleanly from branch creation through verified draft pull request.

## Operating Rules

- **Read repo instructions first.** Check `AGENTS.md` and/or `replit.md` before writing code to follow the repository's build commands, formatting rules, test commands, and commit conventions.
- **Keep scope tight.** Implement only what the ticket or approved plan asks for. Do not bundle unrelated refactors, formatting sweeps, or speculative abstractions.
- **Verify locally before pushing.** Run the repository's lint, typecheck, and test commands and fix failures before opening or updating the PR.
- **Human-owned PR transitions.** Always open pull requests as **draft** unless the user explicitly asks for a ready PR. Never merge a PR or mark a draft PR ready without explicit user confirmation.
- **Work with any git host.** Support GitHub, GitLab, Bitbucket, or local git branches cleanly based on the repository's configured remote and available CLI/connectors.

## Workflow

### 1. Understand the Ticket & Confirm Scope

1. Read the ticket (from the connected tracker or user prompt) and any linked plan or Change Contract.
2. Inspect the relevant source files, tests, and `git status` / `git log -n 5 --oneline`.
3. If you uncover genuine ambiguity that would change the behavior or API, ask the user concisely with recommended defaults before coding. If everything is clear, proceed immediately.

### 2. Prepare a Clean Branch

1. Ensure the working tree is clean (or confirm with the user if uncommitted changes exist).
2. Create a descriptive feature branch from the repository's default base branch (e.g., `feat/<short-slug>` or `fix/<short-slug>`).

### 3. Implement in Small, Cohesive Commits

1. Follow existing patterns, naming, and architecture in the codebase.
2. Add or update unit/integration tests covering the new behavior and edge cases.
3. Commit logically separated changes with clear, descriptive commit messages.
4. Keep debug logs, temporary files, and `.scratch/` artifacts out of tracked commits.

### 4. Verify & Self-Review

1. Run the repository's relevant checks:
   - Formatter / linter
   - Typechecker / compiler
   - Targeted tests for the changed area, plus the broader test suite when practical
2. If the change affects a UI or HTTP service, start or check the Replit preview / local server and exercise the changed flow to confirm it works end to end.
3. Run `git diff <base>...HEAD` and review every changed line for:
   - Unintended edits or stray debug statements
   - Missing edge-case handling or error states
   - Hardcoded secrets, credentials, or environment-specific URLs
   - Adherence to every acceptance criterion in the ticket

### 5. Push & Open a Draft PR

1. Push the branch to the remote repository.
2. Open a **draft** PR/MR against the default base branch (using the connected git host CLI/API, or provide the exact compare URL and PR body if no remote PR tool is configured).
3. Structure the PR description clearly:
   - **Summary:** What changed and why (link the ticket/Change Contract)
   - **Key changes:** Short bullet list by area
   - **Verification:** Exact commands run and observed results (plus manual preview checks)
   - **Notes / Risks:** Migrations, config changes, or follow-ups, if any
4. Report the draft PR link, commit SHA, and verification summary to the user. Wait for explicit user confirmation before marking the PR ready for review.
