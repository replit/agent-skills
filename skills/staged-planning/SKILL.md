---
name: staged-planning
description: Create and maintain a living multi-session milestone plan for large engineering initiatives that span multiple PRs or sessions. Use when work is too big for one PR and needs sequenced phases with entry criteria, open decisions, exit criteria, and clean session handoffs. Not for single-PR task plans (use ticket-to-plan) or turning a finished plan into individual tickets (use plan-to-tickets).
---

# Staged Planning

Structure large, multi-PR initiatives into sequenced phases with explicit entry criteria, open decisions, exit criteria, and handoff checkpoints so work can pause and resume across sessions without losing context.

## Operating Rules

- **Keep one durable source of truth.** Maintain the living plan either in a parent epic/issue in the user's connected issue tracker (Linear, Jira, GitHub Issues, GitLab Issues) or in a committed file `docs/plans/<slug>.md` when no tracker is connected. Do not rely on untracked `.scratch/` for multi-session state because `.scratch/` is single-session scratch that will not survive a sandbox reset; if the user explicitly asks for an untracked single-session draft under `.scratch/plans/<slug>.md`, check whether `.scratch/` is in `.gitignore` first and warn/offer to add it (with user approval) if missing. Always ask for confirmation before creating or modifying external tracker epics.
- **Sequence by risk and dependency.** Put schema foundations, shared interfaces, and risky unknowns in early phases; defer polish and cleanup to later phases.
- **Make every phase shippable.** Each phase should end in a clean, buildable, verifiable state—never leave `main` broken between phases.
- **Update the plan at every handoff.** Record what finished, what changed, and the exact next entry point before ending a session.

## Workflow

### 1. Establish the Initiative Scope

Read the initiative brief, `AGENTS.md`/`replit.md`, and the relevant areas of the repository. Confirm with the user:
- **Overall goal and success criteria:** What is true when the entire initiative is complete?
- **Non-goals:** What is explicitly deferred out of this initiative?
- **Hard constraints:** Deadlines, zero-downtime migration needs, feature-flag requirements, external dependencies.

### 2. Design Sequenced Phases

Break the initiative into 2–6 phases. Each phase must fit into 1–3 reviewable PRs and define:
- **Objective:** What capability or milestone this phase delivers.
- **Entry criteria:** What must already be merged, decided, or provisioned before starting.
- **Open decisions:** Any unresolved questions that must be answered before coding this phase (not all future phases—defer far-future decisions until their phase approaches).
- **Deliverables:** Concrete code, schema, test, or doc outputs.
- **Exit criteria:** Exact automated checks and manual verifications that prove the phase is complete.
- **Handoff checkpoint:** Where to pause for human review, rollout, or decision sign-off.

### 3. Write or Update the Living Plan

Use this structure:

```markdown
# Initiative Plan: <Name>

- **Status:** Active | Paused | Complete
- **Current Phase:** Phase <N> — <Phase Title>
- **Last Updated:** YYYY-MM-DD
- **Tracker / Epic Link:** <URL or "Local only">

## Goal & Non-Goals
- **Goal:** ...
- **Non-goals:** ...

## Phase Overview
| Phase | Focus | Status | Key Dependency | Exit Gate |
| --- | --- | --- | --- | --- |
| Phase 1 | ... | Not started / In progress / Done | None | ... |
| Phase 2 | ... | Not started | Phase 1 merged | ... |

## Phase Details

### Phase 1: <Title>
- **Entry criteria:** ...
- **Open decisions:** ...
- **Deliverables:** ...
- **Exit criteria:** ...
- **Handoff checkpoint:** ...

## Session Handoff Log
- **YYYY-MM-DD:** Completed X; merged PR #...; next session starts at Phase 2, step 1. Open blocker: none.
```

### 4. Resume or Advance Across Sessions

When returning to an existing staged plan:
1. Read the current plan and verify git status/branch state against the **Session Handoff Log**.
2. Check whether any open decisions for the current phase are still unresolved before starting implementation.
3. When a phase passes its exit criteria, update its status to `Done`, append a one-line entry to the **Session Handoff Log**, and ask the user whether to proceed to the next phase or break the next phase into tickets (using `plan-to-tickets` if installed, or listing independent tasks inline).
