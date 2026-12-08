---
name: code-review
description: Perform a structured, risk-tiered code review of a branch or PR diff against its ticket, Change Contract, and repo conventions, reporting findings grouped by severity with exact file and line references. Use before requesting human review or when reviewing a colleague's PR. Not for visual HTML walkthroughs (use review-visually) or final merge-gate audits (use merge-readiness).
---

# Code Review

Review a pull request or branch diff systematically across correctness, security, tests, and maintainability, and report actionable findings grouped by severity.

## Operating Rules

- **Review the actual diff and surrounding context.** Always inspect the full diff against the base ref (`git diff <base>...HEAD`) and read surrounding lines of modified files so you do not miss invariants or callers outside the diff hunk.
- **Stay read-only.** Do not edit code, push commits, post external PR review comments, or approve/merge a PR unless the user explicitly asks you to.
- **Anchor every finding in code.** Every issue must cite an exact file path, line range, concrete failure mode or risk, and a clear suggested fix. Avoid vague nitpicks or style bikeshedding already handled by a formatter.
- **Check against stated intent.** Compare the implementation against the linked ticket, Change Contract (`docs/change-contracts/`), and `AGENTS.md`/`replit.md` rules.

## Workflow

### 1. Gather Scope & Diff

1. Identify the base branch/ref and inspect `git diff <base>...HEAD --stat` plus the full diff.
2. Read `AGENTS.md` / `replit.md` and any linked ticket, plan, or Change Contract.
3. Note the overall risk profile: does the diff touch auth, permissions, billing, database migrations, concurrency, or public APIs?

### 2. Evaluate Across Four Lenses

1. **Correctness & Edge Cases**
   - Logic bugs, off-by-one errors, null/empty/zero handling, timezone or encoding assumptions
   - Error propagation, partial failure handling, idempotency, race conditions
   - Alignment with every requirement in the ticket or Change Contract
2. **Security & Data Safety**
   - AuthN/AuthZ checks on new or modified endpoints/actions
   - Injection risks (SQL, command, XSS, path traversal, SSRF)
   - Secret handling, PII exposure in logs/responses, destructive migration safety
3. **Test Coverage & Verification**
   - Do new/updated tests cover both happy paths and failure/boundary cases?
   - Are tests asserting real behavior rather than tautological mocks?
   - Are migrations, config changes, or UI flows actually exercised?
4. **Maintainability & Blast Radius**
   - Unnecessary scope creep, dead code, or accidental changes outside the ticket
   - Backward compatibility for existing callers, schemas, and feature flags
   - Clarity of public interfaces and error messages

### 3. Present Risk-Tiered Findings

Group findings strictly into three tiers (omit empty tiers or note `None`):

```markdown
## Code Review Summary
- **Scope:** `<branch or PR>` vs `<base>` (`<N>` files changed)
- **Overall Assessment:** Ready for human review | Changes recommended before merge | Needs clarification

### Must Fix
- **[Correctness / Security] `path/to/file.ts:42-55`** — <Clear description of the bug/risk and when it triggers.>
  - **Suggested fix:** <Concrete fix or code snippet>

### Should Consider
- **[Maintainability / Tests] `path/to/file.ts:108`** — <Concrete improvement and why it matters.>
  - **Suggested fix:** <Brief suggestion>

### Questions for Author
- **`path/to/migration.sql:12`** — <Specific question whose answer determines whether the code is safe>
```

Keep the tone direct, constructive, and specific. If the diff is clean with no blocking issues, say so plainly and note what you checked.
