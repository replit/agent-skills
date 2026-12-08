---
name: diagnose-bug
description: Run reproducible, hypothesis-driven debugging to prove the root cause of a bug before editing production code. Use when a failure, crash, wrong output, or flaky test has an unknown cause and needs systematic investigation. Not for implementing an already-understood fix (use implement-ticket) or running acceptance checks on a finished branch (use verify-change).
---

# Diagnose Bug

Find and prove the root cause of a bug through reproduction, ranked hypotheses, and targeted runtime evidence before modifying production code.

## Operating Rules

- **Reproduce before theorizing.** Establish a reliable, minimal reproduction (failing test, CLI command, API call, or UI flow) first. If you cannot reproduce locally, state exactly what you tried and what environmental difference blocks reproduction.
- **Prove the cause before fixing.** Do not apply speculative patches or shotgun edits hoping the symptom disappears. Gather direct evidence (stack trace, log line, variable state, query output, or minimal test) that confirms the mechanism.
- **Keep production code untouched during diagnosis.** Avoid leaving temporary `console.log`/`print` statements or experimental edits in tracked files. Clean up any diagnostic instrumentation once you have the evidence.
- **Separate facts from hypotheses.** Clearly label what you directly observed versus what you infer.

## Workflow

### 1. Capture the Symptom & Environment

Gather the exact failure details:
- Expected behavior vs. actual behavior
- Exact error message, stack trace, HTTP status, or failing test name
- Scope: when did it start (recent commit, dependency bump, config change, specific input)?
- Check `git log -n 10 --oneline` and `AGENTS.md`/`replit.md` for recent changes and how to run the app/tests locally.

### 2. Establish a Reliable Reproduction

Create the fastest repeatable trigger for the bug in the Replit project or sandbox:
- **Best:** A focused automated test or single CLI/curl command that fails deterministically in seconds.
- **If UI/runtime only:** Exact steps against the local dev server/preview with captured console/server logs.
- **If intermittent/flaky:** Note the failure rate and conditions (concurrency, timing, ordering, state leakage) under which it occurs.

### 3. Form Ranked Hypotheses & Test Them

List 2–4 concrete, falsifiable hypotheses ranked by likelihood, then test the top candidate with the cheapest discriminating check:
- Inspect the exact code path, data transformations, state transitions, and boundary conditions.
- Check configuration, environment variables (by name/presence—never print secret values), database state, or dependency versions when relevant.
- Use targeted logging, a debugger, or a minimal isolated test to confirm or rule out each hypothesis.
- When a hypothesis is disproved, record why and move to the next one rather than forcing it to fit.

### 4. Report Confirmed Root Cause & Proposed Fix

Once you have direct evidence proving the root cause, summarize clearly:

```markdown
## Bug Diagnosis: <Short Title>

### Reproduction
- **Command / Steps:** `<exact command or steps>`
- **Observed Failure:** <exact error or wrong output>

### Confirmed Root Cause
- **Location:** `<file:line>`
- **Mechanism:** <Clear explanation of why the failure happens, backed by the evidence you observed>

### Hypotheses Ruled Out
- <Brief note on any plausible causes checked and eliminated>

### Proposed Fix & Regression Test
- **Fix:** <Minimal, targeted change to address the root cause—not just the symptom>
- **Regression test:** <Exact test case that fails before the fix and passes after>
- **Blast radius / Risks:** <Other callers or edge cases affected>
```

Ask the user if they want you to proceed with implementing the fix and regression test (or proceed directly if the user already asked you to both diagnose and fix the bug).
