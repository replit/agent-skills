---
name: technical-research
description: Run a focused, evidence-backed technical spike and write a decision memo in .scratch/ separating verified facts from open risks. Use when evaluating libraries, APIs, platform limits, performance bottlenecks, or unfamiliar subsystems before committing to an implementation. Not for building interactive UI spikes (use prototype) or debugging a failing behavior (use diagnose-bug).
---

# Technical Research

Answer a specific engineering question with primary evidence—source code, official documentation, live API behavior, or measured benchmarks—and leave behind a reusable decision memo.

## Operating Rules

- **Anchor on a concrete decision.** Do not start open-ended reading without writing down the exact question to answer and what decision it unblocks.
- **Prefer primary sources.** Verify claims against actual source code, installed package versions, official vendor docs, or small runnable probes in the Replit sandbox rather than relying on memory or secondhand blog posts.
- **Separate facts from assumptions.** Every load-bearing claim in the memo must cite a file path, line range, command output, or URL. Label unverified points clearly as open questions or assumptions.
- **Keep the repo clean.** Write research memos under `.scratch/research/<slug>.md` and clean up any temporary probe scripts before finishing. Before writing to `.scratch/`, check whether `.scratch/` is in `.gitignore`; if it is missing, warn the user and offer to add it (with their approval) first. Note that `.scratch/` is single-session scratch and will not survive a sandbox reset—if the memo must persist across sessions, commit it under `docs/` or copy it to the team's tracker/wiki.

## Workflow

### 1. Frame the Spike

State four items up front (confirm with the user if the prompt is broad):
1. **Decision to unblock:** What choice depends on this research?
2. **Evaluation criteria:** What matters most (e.g., latency, licensing, TypeScript support, auth model, maintenance cost, Replit sandbox compatibility)?
3. **Time/scope boundary:** Which candidates or subsystems are in scope, and which are out of scope?
4. **Target output:** Decision memo in `.scratch/research/<slug>.md` plus a concise summary in chat.

### 2. Gather Primary Evidence

Use the fastest reliable method for each question:
- **Local codebase:** Search and read relevant modules, lockfiles, configs, and tests directly. For large, multi-directory explorations, you may delegate read-only searches to an explorer subagent if available.
- **External libraries & APIs:** Read official documentation and release notes; verify version compatibility against the project's actual runtime and lockfile.
- **Empirical probes:** When behavior is unclear (e.g., rate limits, serialization quirks, CLI flags, query plans), run a minimal read-only script in the sandbox and capture the exact command and output. Never run destructive probes against production systems.

### 3. Write the Decision Memo

Save the findings to `.scratch/research/<slug>.md`:

```markdown
# Research Memo: <Topic>

- **Date:** <YYYY-MM-DD>
- **Decision to unblock:** <Exact decision>
- **Recommendation:** <One-sentence recommendation>

## Summary of Findings
- <3–5 bullet takeaways leading with the answer>

## Verified Facts
- <Fact 1> — Source: `<file:line>`, `<command>`, or `<URL>`
- <Fact 2> — Source: ...

## Options Evaluated
| Candidate | Strengths | Weaknesses / Constraints | Fit for Criteria |
| --- | --- | --- | --- |
| Option A | ... | ... | High / Medium / Low |
| Option B | ... | ... | High / Medium / Low |

## Open Risks & Unknowns
- <Anything that could not be verified locally or requires stakeholder/vendor confirmation>

## Recommended Next Step
- <Concrete next action, e.g., build a quick prototype, write an ADR, or proceed to planning>
```

### 4. Present the Outcome

Present the saved memo as a user-facing file asset (and summarize the recommendation, top verified facts, and remaining unknowns inline in chat) rather than only printing the local `.scratch/` file path, since local sandbox paths are not clickable for users in Replit chat. Do not start implementing production changes until the user decides how to proceed.
