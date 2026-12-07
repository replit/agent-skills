---
name: ticket-to-plan
description: Turn a ticket, issue, or feature request into a concise technical implementation plan after inspecting the codebase first. Use when scoping a single-PR feature, refactor, or bug fix where product or technical details need clarification before coding. Not for multi-session epics (use staged-planning), formal test-backed specifications (use change-contract), or comparing major system architectures (use architecture-design).
---

# Ticket to Plan

Turn an issue, ticket, or feature prompt into a concrete implementation plan by inspecting the repository first and asking only about genuinely unresolved decisions.

## Operating Rules

- **Read the codebase before asking questions.** Never ask the user about file paths, frameworks, schemas, naming conventions, or existing behavior that you can determine by reading the repository.
- **Ask once, in a compact batch.** Group all genuine unknowns into a single concise list, each with a recommended default so the user can approve or override quickly.
- **Stay read-only during planning.** Do not edit production code, create branches, or open pull requests until the user confirms the plan.
- **Work with any tracker or none.** Read ticket details from whichever connected issue tracker the user has (Linear, Jira, GitHub Issues, GitLab Issues) or directly from pasted text or a local Markdown file.

## Workflow

### 1. Gather Context

1. Read the ticket or user prompt, including linked parent issues, comments, and acceptance criteria.
2. Read repository instructions (`AGENTS.md` or `replit.md`) if present to learn build commands, test conventions, and architectural rules.
3. Inspect the relevant source files, schemas, routes, tests, and recent git history (`git log -n 10 --oneline`) to understand how similar changes are built in this codebase.

### 2. Separate Resolved Facts from Real Unknowns

Before writing a single question, sort every detail into two buckets:
- **Resolved from code or ticket:** Existing patterns, data types, auth middleware, error conventions, test runners. State these briefly as confirmed assumptions—do not turn them into questions.
- **Genuinely unresolved:** Product edge cases, breaking API behavior, migration/backfill expectations, backwards compatibility, permission boundaries, or rollout constraints that the code and ticket do not specify.

If there are no genuine unknowns, skip the question step and present the plan directly.

If unknowns remain, ask them in **one compact message** (ideally 2–5 items):
- Number each question.
- State why it affects the implementation.
- Provide a clear **Recommended default** for each item.

### 3. Write the Implementation Plan

Once unknowns are resolved (or if none existed), present a structured plan:

```markdown
# Plan: <Short Title>

## Goal & Scope
- **Objective:** <1–2 sentences on what changes and why>
- **In scope:** <bullet list>
- **Out of scope:** <bullet list>

## Confirmed Context
- <Key facts verified from the codebase and ticket>

## Proposed Changes
| Area | Files / Modules | Change Summary |
| --- | --- | --- |
| Data / Schema | `path/to/schema` | ... |
| API / Logic | `path/to/handler` | ... |
| UI / Client | `path/to/component` | ... |
| Tests | `path/to/test` | ... |

## Data, API & Edge Cases
- <Backward-compatibility notes, migrations, validation rules, error states, empty/boundary cases>

## Rollout & Risks
- <Feature flags, config/env vars, performance or security considerations, rollback path>

## Verification Plan
- **Automated checks:** `<exact lint, typecheck, and test commands from the repo>`
- **Manual verification:** <steps to verify in the Replit preview or local sandbox>
```

If the user asks to persist the plan locally for the current session, check whether `.scratch/` is listed in `.gitignore` first (if not, warn the user and offer to add `.scratch/` to `.gitignore` with their approval), then save it under `.scratch/plans/<slug>.md`. Note that `.scratch/` is single-session scratch and will not survive a sandbox reset; for multi-session work, use a connected tracker or a committed file under `docs/plans/`.

### 4. Hand Off Cleanly

End by asking the user to approve the plan or request adjustments. Once approved:
- For a single-PR task, proceed directly to implementation (or use `implement-ticket` if installed).
- If the scope turns out to span multiple PRs or sessions, switch to a phased milestone plan (use `staged-planning` if installed, or break the plan into sequenced phases with clear exit criteria inline).
- If the work needs a strict, versioned test-backed agreement before coding, draft a Change Contract under `docs/change-contracts/` (use `change-contract` if installed).
