---
name: plan-to-tickets
description: Break an approved plan, spec, or Change Contract into dependency-ordered, independently shippable engineering tasks, preview the full list for approval, and publish to the connected issue tracker or local Markdown. Use when turning a plan into actionable tickets for solo or parallel execution. Not for writing the plan itself (use ticket-to-plan or staged-planning).
---

# Plan to Tickets

Convert an approved technical plan, Change Contract, or milestone phase into small, independently shippable, testable engineering tasks with explicit dependencies—and get human approval before publishing anything to an external tracker.

## Operating Rules

- **Preview before publishing.** Always display the complete proposed ticket list—including titles, scopes, dependencies, and target project/parent—and wait for explicit human approval before creating or updating tickets in any external tracker.
- **Design for clean, reviewable PRs.** Each ticket should represent one cohesive, testable slice of work (ideally 1 PR) that leaves the repository buildable and passing tests when merged.
- **Make dependencies explicit.** Use clear `blocked-by` relationships so contributors and parallel agents know which tasks can run concurrently and which must wait.
- **Provider-neutral output.** Publish to whichever tracker the user has connected (Linear, Jira, GitHub Issues, GitLab Issues). If no tracker is connected—or the user prefers local files—write single-session tickets to `.scratch/tickets/<plan-slug>.md` (first checking whether `.scratch/` is in `.gitignore` and warning/offering to add it with user approval if missing; note that `.scratch/` will not survive a sandbox reset, so use a committed `docs/plans/` file if the list must persist across sessions).

## Workflow

### 1. Read the Source Plan & Codebase

1. Read the approved plan, Change Contract, or milestone phase.
2. Check the repository layout (`AGENTS.md`/`replit.md`, key directories) so file-ownership boundaries between tickets are realistic and non-overlapping where possible.
3. If publishing to an external tracker, inspect the target team/project/repo, labels, parent epic (if any), and any required tracker-specific fields—such as Jira issue types, project keys, or required custom fields, or Linear team IDs and workflow states—before previewing the ticket list so publishing does not fail on schema validation.

### 2. Decompose into Independent, Ordered Tasks

Split the work into vertical or interface-aligned slices:
- Put shared schemas, contracts, and foundational migrations first.
- Keep parallelizable tasks disjoint by module/file ownership wherever practical so multiple contributors (or `implement-parallel` if installed) can work without merge conflicts.
- Avoid creating meaningless micro-tickets (like "add types" with no caller or test) or giant catch-all tickets.

For every ticket, include:
- **ID (temporary):** `T1`, `T2`, ...
- **Title:** Action-oriented, concise (`<Verb> <concrete artifact or behavior>`)
- **Blocked by:** `None` or list of prerequisite task IDs (e.g., `T1`)
- **Scope:** Bullet list of exact behaviors and primary files/modules touched
- **Out of scope:** Explicit boundaries so work does not bleed into sibling tickets
- **Acceptance check:** Concrete test command or observable behavior proving the ticket is done

### 3. Present the Preview for Human Approval

Show a summary table first, followed by the full task cards:

```markdown
## Proposed Ticket Breakdown: <Initiative / Plan>
- **Target:** <Linear team / Jira project / GitHub repo / Local `.scratch/tickets/<slug>.md`>
- **Parent Epic / Issue:** <Link or None>

| # | Title | Blocked By | Parallelizable? | Primary Area |
| --- | --- | --- | --- | --- |
| T1 | ... | None | Foundation | `src/db/` |
| T2 | ... | T1 | Yes (with T3) | `src/api/` |
| T3 | ... | T1 | Yes (with T2) | `src/ui/` |
```

Ask the user to review, adjust ordering/splitting if needed, and explicitly approve publishing.

### 4. Publish & Summarize

After explicit approval:
- **Connected tracker:** Create the issues in dependency order, wire up parent/epic links and `blocked-by` relations where the tracker supports them, and return a clean table of created ticket IDs and URLs.
- **Local fallback:** Write `.scratch/tickets/<plan-slug>.md` with checkboxes (`[ ]`) and all task details.

Highlight which tasks are immediately unblocked and ready to pick up first.
