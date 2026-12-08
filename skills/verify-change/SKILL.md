---
name: verify-change
description: Run end-to-end verification of a branch or PR against its acceptance criteria by executing the live application, API, CLI, or UI in Replit and reporting structured Pass, Fail, Blocked, or Unrun evidence. Use before marking a PR ready for review or after a fix lands. Not for writing unit tests before coding (use tdd) or static diff review (use code-review).
---

# Verify Change

Prove that a branch or pull request actually works at runtime against its acceptance criteria—not just that unit tests compile—and deliver structured evidence with exact commands and observed outputs.

## Operating Rules

- **Exercise real entry points.** Run the actual application, HTTP server, CLI binary, or Replit preview in the sandbox rather than relying solely on mocked tests or static code reading.
- **Never fabricate or extrapolate status.** Mark a scenario `Pass` only when you directly ran it and observed the expected result. Use `Fail`, `Blocked`, or `Unrun` honestly when a check fails, lacks required external credentials/services, or could not be executed.
- **Report exact evidence.** Include the exact command, endpoint, or UI interaction and the concrete observed output (HTTP status, response body snippet, exit code, or UI state). Never print secret values or tokens.
- **Keep verification read-only on production.** Run checks against local sandbox services, test databases, or isolated preview environments—never mutate production customer data.

## Workflow

### 1. Gather Acceptance Criteria

Collect every requirement that defines "done" from:
- The linked ticket, Change Contract (`docs/change-contracts/`), or PR description
- The git diff (`git diff <base>...HEAD --stat`) to identify affected entry points and edge cases
- `AGENTS.md` / `replit.md` for startup commands, seed scripts, and test commands

Turn these into a numbered verification checklist (`V1`, `V2`, ...) covering happy paths, error/boundary cases, and regression checks.

### 2. Start the Local Environment & Run Automated Checks

1. Run the repository's automated baseline checks (lint, typecheck, unit/integration tests) and record exact commands and exit codes.
2. Start the application or service in the Replit project or sandbox (confirming it binds cleanly and passes health checks).
3. Inspect server logs for startup errors, unhandled rejections, or migration issues.

### 3. Exercise Each Scenario End to End

For each checklist item:
- **API / Backend:** Send real HTTP requests (e.g., via `curl`) covering valid inputs, invalid inputs, and auth/permission boundaries; verify both response payloads and persisted state.
- **UI / Frontend:** Load the running Replit preview or headless browser, perform the user flow, verify visible state changes, and check browser console and network logs for errors.
- **CLI / Jobs:** Invoke the real CLI command or job entrypoint with representative inputs and inspect exit codes, stdout/stderr, and output artifacts.

If a scenario requires an external sandbox/credential that is unavailable, mark it `Blocked` and state the exact missing prerequisite.

### 4. Deliver the Verification Report

Present a structured report ready to paste into a PR description or comment:

```markdown
## Verification Report
- **Branch / Commit:** `<branch>` (`<short-sha>`)
- **Overall Result:** Pass | Fail | Partial (Blocked/Unrun items remain)

### Automated Checks
| Check | Command | Status | Notes |
| --- | --- | --- | --- |
| Lint / Typecheck | `<cmd>` | Pass / Fail | <brief output> |
| Tests | `<cmd>` | Pass / Fail | <counts / duration> |

### Acceptance Scenarios
| ID | Scenario | Status | Exact Procedure | Observed Evidence |
| --- | --- | --- | --- | --- |
| V1 | <Happy path> | Pass | `curl -s ...` | HTTP 200; row persisted in DB |
| V2 | <Error case> | Fail | `curl -s ...` | Expected 400, got 500 (`<error>`) |
| V3 | <External webhook> | Blocked | Requires third-party sandbox key | Missing `WEBHOOK_TEST_KEY` |

### Follow-Ups / Blockers
- <Actionable next step for any Fail, Blocked, or Unrun item>
```

If any item failed, clearly separate the failing behavior and evidence so it can be fixed cleanly before asking a human to review or merge.
