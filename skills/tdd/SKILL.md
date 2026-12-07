---
name: tdd
description: Practice test-driven development in Replit's fast sandbox loop by writing one failing behavior test first, confirming it fails for the right reason, implementing the minimal code to pass, and refactoring safely while keeping test doubles restricted to external boundaries. Use when building features or bug fixes with testable logic, APIs, or data flows. Not for post-hoc end-to-end PR verification (use verify-change).
---

# Test-Driven Development (TDD)

Build reliable behavior iteratively using short red-green-refactor cycles in Replit's sandbox, anchoring every cycle on observable public behavior rather than internal implementation details.

## Operating Rules

- **Write one failing test first.** Never write the production implementation and its tests in one big batch. Start with a single focused acceptance, contract, or unit test for the next concrete behavior.
- **Confirm the failure is real.** Run the targeted test command before writing production code and verify it fails for the expected reason (missing behavior or wrong result)—not because of a syntax error, broken import, or misconfigured runner.
- **Test public behavior, not private internals.** Assert on return values, HTTP responses, CLI outputs, rendered UI states, or persisted database records—never on private helper call counts or internal class fields that break during refactoring.
- **Prefer real local dependencies over mocks.** In a Replit project or sandbox, use real local databases (e.g., local Postgres/SQLite test instances), real file systems, and real in-process servers whenever available. Confine stubs, fakes, and mocks strictly to **external boundaries**: third-party HTTP APIs, payment/email providers, system clocks, and non-deterministic randomness.
- **Keep each cycle small.** One behavior per cycle; refactor only while tests are green.

## Workflow

### 1. Discover the Test Setup

Before writing the first test:
1. Check `AGENTS.md`/`replit.md` and package/build manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.) to find the exact test runner and how to run a **single test file or test case** fast.
2. Inspect 1–2 existing test files nearby to match assertion style, fixtures, database setup/teardown, and naming conventions.

### 2. List the Next Behaviors

Write a short checklist of the 3–6 concrete behaviors to build (starting with the simplest happy path, then boundary cases, then error handling). Work through them **one at a time**.

### 3. Run the Red → Green → Refactor Loop

For each behavior on the list:

1. **Red — Write one failing test:**
   - Express the observable contract clearly in the test name and assertions.
   - Run the narrow single-test command.
   - Verify the test fails for the exact missing behavior.
2. **Green — Write the minimal production change:**
   - Implement the simplest clean code that makes the failing test pass without breaking existing tests.
   - Run the targeted test command and confirm it passes.
3. **Refactor — Clean up while green:**
   - Remove duplication, clarify naming, or tighten types/error handling only if it genuinely improves readability.
   - Re-run the targeted test command to prove behavior did not change.

### 4. Finish with Broader Verification

Once all planned behaviors pass:
1. Run the relevant module or full test suite plus the repo's linter and typechecker.
2. Review the new tests to confirm:
   - Every requirement and edge case has a clear test.
   - No unnecessary mocks were introduced for internal modules or local databases.
   - Tests are deterministic (no flaky sleeps, order-dependent global state, or live third-party network calls).
3. Summarize the behaviors covered, exact test commands run, and passing counts.
