---
name: implement-parallel
description: Execute multiple independent engineering tasks in parallel using Replit subagents and isolated git worktrees, then integrate onto one feature branch, run full repo verification, and open a draft PR. Use when 2 to 4 approved tasks have clean, non-overlapping file ownership. Not for a single task (use implement-ticket) or tightly coupled changes sharing the same files.
---

# Implement Parallel

Accelerate multi-task delivery by partitioning independent tasks by file ownership, running isolated workers in separate git worktrees, integrating the results onto a single feature branch, and verifying the combined result before opening a draft PR.

## Operating Rules

- **Verify true independence first.** Only parallelize tasks that touch disjoint files or modules. If two tasks must modify the same core files or schema migrations, execute them sequentially instead.
- **Isolate every worker.** Give each subagent its own git worktree and dedicated branch so workers never overwrite each other's files, build caches, or git index.
- **Integrate and re-verify as a whole.** Passing isolated worker tests does not prove the combined branch works. Always merge/cherry-pick onto one integration branch and run the repository's full lint, typecheck, and test suite.
- **Keep the PR in draft.** Open the resulting PR/MR as a **draft** and never mark it ready or merge it without explicit user confirmation.
- **Graceful fallback.** If subagents or git worktrees are unavailable in the current environment, fall back to executing the partitioned tasks sequentially on dedicated commits and note the fallback to the user.

## Workflow

### 1. Partition Tasks & File Ownership

Before spawning any worker:
1. Read `AGENTS.md`/`replit.md` and the approved task list or plan.
2. Confirm that any shared foundation (e.g., base types, schema, or shared interface) is already committed on the base integration branch `feat/<initiative-slug>`.
3. Assign each parallel task (typically 2–4 tasks) a strict **file-ownership boundary**:
   - **Task A:** Owned paths (e.g., `src/api/orders/**`, `tests/api/orders/**`)
   - **Task B:** Owned paths (e.g., `src/ui/orders/**`, `tests/ui/orders/**`)
4. Confirm no shared lockfiles, generated files, or migration sequence numbers will collide—or designate one explicit owner for them.

### 2. Create Isolated Git Worktrees

From the integration branch `feat/<initiative-slug>`, create one worktree per parallel task outside the main working tree (for example under `/tmp/worktrees/<task-id>` or `.scratch/worktrees/<task-id>`—if using `.scratch/`, check whether `.scratch/` is in `.gitignore` first and warn/offer to add it with user approval if missing, noting `.scratch/` is single-session scratch that does not survive a sandbox reset):

```bash
git worktree add -b feat/<initiative-slug>-<task-id> <worktree-path> feat/<initiative-slug>
```

Account for single-sandbox resource sharing before dispatching workers:
- **Untracked dependencies & env files:** New git worktrees do not copy untracked `node_modules`, `.venv`, build caches, or `.env` files. Bootstrap or symlink read-only dependencies and copy required local `.env` files into each worktree before running worker checks.
- **Shared ports & local databases:** Parallel subagents in one Replit sandbox share the same localhost network namespace and local database instances. Assign distinct `PORT` values and isolated test databases/schemas per worktree when tests bind ports or mutate DB state—or run stateless unit/typecheck/lint suites in parallel per worktree and serialize shared-DB integration tests on the integrated branch.

### 3. Dispatch Parallel Workers

Spawn one subagent per task with a self-contained brief containing:
- Exact worktree path and branch name (instructing it to operate strictly inside that directory)
- Task requirements, acceptance criteria, and relevant `AGENTS.md`/`replit.md` rules
- Explicit list of **owned paths** it may edit (and instruction to stop and report if an out-of-scope file must change)
- Exact local lint/typecheck/test commands to run before finishing
- Requirement to commit its changes cleanly on its worktree branch and report the commit SHA, files changed, and test results

### 4. Integrate & Verify Combined Branch

Once all workers finish:
1. Inspect each worker's diff (`git diff feat/<initiative-slug>..feat/<initiative-slug>-<task-id>`) and confirm it respected file boundaries and passed its isolated checks.
2. Integrate each worker branch onto `feat/<initiative-slug>` via fast-forward merge, no-ff merge, or cherry-pick in dependency order. Resolve any unexpected conflict carefully rather than blindly overwriting.
3. Remove the temporary worktrees and worker branches cleanly:
   ```bash
   git worktree remove <worktree-path>
   git branch -d feat/<initiative-slug>-<task-id>
   ```
4. Run the **full repository verification** (lint, typecheck, unit/integration tests, and preview check if UI/API changed) on the combined `feat/<initiative-slug>` branch. Fix any integration issues with a clean follow-up commit.

### 5. Open Draft PR & Report

1. Push `feat/<initiative-slug>` and open a **draft** PR/MR on the repository's git host.
2. Summarize each integrated task, the combined verification results, and any follow-ups. Keep the PR in draft until the user explicitly approves marking it ready.
