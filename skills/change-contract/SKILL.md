---
name: change-contract
description: Author a one-page, versioned Change Contract in docs/change-contracts/ that pairs observable requirements (Agreement) with exact, runnable verification checks (Proof) before coding starts. Use for high-stakes, tricky, or hard-to-reverse changes where humans and Agent need an explicit, testable definition of done. Not for casual task plans (use ticket-to-plan) or multi-session roadmaps (use staged-planning).
---

# Change Contract

Create a short, versioned, git-tracked specification in `docs/change-contracts/` that binds what the change must do (**Agreement**) to how it will be proven (**Proof**) before any production code is written.

## Operating Rules

- **One page, high signal.** Keep the contract concise enough that a human reviewer can read and approve it in two minutes.
- **Every requirement needs a proof.** Never write a vague requirement like "works smoothly" or "handles errors properly." Pair every Agreement item (`A1`, `A2`, ...) with a concrete, runnable Proof check (`P1`, `P2`, ...)—an exact command, test case, API request, or observable UI check.
- **Agree before coding.** Present the draft contract and get explicit human approval before implementing against it.
- **Commit cadence default:** For single-PR changes, commit the Change Contract in the same PR as the implementation so reviewers see the agreement and proof alongside the diff. For multi-PR or high-risk initiatives, merge the approved Change Contract first as a standalone PR before implementation PRs begin.
- **Version changes explicitly.** If requirements change mid-implementation, bump the contract's `Revision` field and log the reason in the Revision History rather than silently drifting from the agreement.

## Workflow

### 1. Ground the Contract in the Codebase

1. Read the ticket/request and repository rules (`AGENTS.md` or `replit.md`).
2. Inspect the affected modules, data models, API routes, and existing test suites so every file path, endpoint, and test command in the contract is real.
3. Clarify any genuinely ambiguous requirements with the user before drafting (offer recommended defaults).

### 2. Draft the Change Contract

Save the file as `docs/change-contracts/<YYYY-MM-DD>-<kebab-case-slug>.md` (or follow existing naming if `docs/change-contracts/` already has files).

Use this inline template:

```markdown
# Change Contract: <Short Title>

- **Status:** Draft | Approved | Verified | Superseded
- **Revision:** 1
- **Date:** YYYY-MM-DD
- **Linked Issue / PR:** <URL or ID>

## Scope
- **In scope:** <Concrete behaviors and modules covered>
- **Out of scope:** <Explicit exclusions to prevent scope creep>
- **Constraints / Invariants:** <Backward compatibility, performance, security, or data rules that must not regress>

## Agreement (Observable Requirements)
- **A1:** <Exact observable behavior under given inputs/state>
- **A2:** <Exact error or edge-case behavior>
- **A3:** <Data persistence, permission, or side-effect requirement>

## Proof (Verification Matrix)
| ID | Covers | Check Type | Exact Command or Procedure | Expected Result |
| --- | --- | --- | --- | --- |
| P1 | A1 | Automated test | `npm test -- path/to/spec` | Passes with new test cases covering A1 |
| P2 | A2 | API / CLI check | `curl -s -i ...` | Returns HTTP 400 with error code `INVALID_INPUT` |
| P3 | A3 | UI / Preview | Open `/route` in Replit preview and perform X | Shows Y; database row updated |
| P4 | Invariants | Full suite | `<repo lint/typecheck/test command>` | Exit code 0, zero regressions |

## Rollout & Rollback
- **Rollout notes:** <Migrations, feature flags, env vars, deploy order>
- **Rollback path:** <How to safely revert if an issue appears>

## Revision History
- **Rev 1 (YYYY-MM-DD):** Initial draft.
```

### 3. Review & Lock the Agreement

Present the contract to the user and ask them to:
1. Confirm the **Agreement** items match their intent.
2. Confirm the **Proof** checks are sufficient to call the work done.

Once approved, update `Status` to `Approved`. During implementation and verification (via `implement-ticket`, `tdd`, or `verify-change` if installed, or directly), run every Proof item and record pass/fail evidence before marking the contract `Verified`.
