---
name: merge-readiness
description: Run a strictly read-only 7-point merge-readiness audit pinned to the current PR head commit SHA covering CI status, approvals, unresolved threads, merge conflicts, diff sanity, verification evidence, and rollback risk. Use right before a human decides whether to merge a PR. Not for line-by-line code critique (use code-review) or running new tests (use verify-change).
---

# Merge Readiness

Give a human reviewer or author an objective, read-only 7-point merge-readiness audit pinned to the exact PR head commit SHA so they can safely decide whether to merge.

## Operating Rules

- **Strictly read-only.** Never merge the PR, never approve the PR, never mark a draft PR ready, never resolve review threads, and never push commits during this audit.
- **Pin every check to the exact head SHA.** Record the PR's current head commit SHA at the start of the audit. If CI runs or review approvals apply to an older commit, flag that explicitly rather than treating stale checks as passing.
- **Distinguish verified from unavailable.** If the connected git host API/CLI cannot read one of the 7 signals (for example, branch protection rules or private CI logs), mark that check `Unknown` with the exact reason—never assume `Pass`.
- **Provider-neutral.** Works with GitHub, GitLab, Bitbucket, or local git inspection (noting which remote-only checks could not be queried if no git host connector/CLI is available).

## The 7-Point Audit

Inspect each of the following 7 gates for the target PR/MR:

1. **CI & Required Checks**
   - Are all required CI pipelines, status checks, and builds green **on the current head SHA**?
   - Flag any pending, failed, skipped, or stale checks.
2. **Review Approvals & Draft Status**
   - Is the PR out of draft?
   - Does it have the required human approvals (including code owners, if configured) for the current revision?
3. **Unresolved Review Threads**
   - Are there any open review comments, requested changes, or unanswered questions?
4. **Branch Freshness & Merge Conflicts**
   - Is the branch mergeable against the target base branch with zero merge conflicts?
   - Note if the branch is significantly behind the base branch.
5. **Diff & Scope Sanity**
   - Does `git diff --stat` match the PR's stated purpose?
   - Flag accidental files (`.scratch/`, debug artifacts, unrelated lockfile churn, hardcoded secrets, or unintended config edits).
6. **Verification Evidence**
   - Does the PR description or linked checks contain concrete verification evidence (commands run, test results, screenshots for UI changes, or Change Contract proof)?
7. **Rollback, Migration & Release Risk**
   - Are there database migrations, destructive schema changes, new required env vars, feature flags, or deploy-order dependencies?
   - Is a clean rollback path documented if the change causes an issue after merge?

## Output Format

Lead with a clear verdict, then present the 7-point table pinned to the head SHA:

```markdown
## Merge-Readiness Audit: <PR # / Title>
- **Head Commit SHA:** `<full-or-short-sha>`
- **Target Base:** `<base-branch>`
- **Verdict:** Ready for human merge | Blocked (<N> blockers) | Needs human judgment

| # | Gate | Status | Details |
| --- | --- | --- | --- |
| 1 | CI & required checks | Pass / Fail / Pending / Unknown | ... |
| 2 | Approvals & draft status | Pass / Fail / Unknown | ... |
| 3 | Unresolved threads | Pass / Fail / Unknown | ... |
| 4 | Merge conflicts & freshness | Pass / Fail / Warn | ... |
| 5 | Diff & scope sanity | Pass / Warn / Fail | ... |
| 6 | Verification evidence | Pass / Warn / Fail | ... |
| 7 | Rollback & migration risk | Pass / Warn / Fail | ... |

### Blockers to Clear Before Merging
- <Numbered list of concrete blockers, or "None">

### Human Decision Note
This audit is read-only. Merge only after reviewing the items above on your git host.
```
