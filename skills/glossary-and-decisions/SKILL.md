---
name: glossary-and-decisions
description: Maintain a lightweight repo GLOSSARY.md for shared domain terminology and concise Architecture Decision Records in docs/adr/ for hard-to-reverse technical choices. Use when onboarding onto a codebase, resolving naming confusion, or recording a finalized architectural tradeoff in git. Not for exploring new architectural options (use architecture-design) or collecting pending team sign-offs (use align-decisions).
---

# Glossary and Decisions

Keep two small, high-signal repository documents up to date so humans and agents share the same vocabulary and understand why key technical choices were made:
1. `GLOSSARY.md` — a flat table of domain and product terms mapped to code.
2. `docs/adr/NNNN-<slug>.md` — short Architecture Decision Records for durable, hard-to-reverse technical choices.

## Operating Rules

- **Verify every pointer against the repo.** Never add a file path, symbol name, or table name to `GLOSSARY.md` or an ADR without confirming it exists in the current codebase.
- **Keep both artifacts concise.** A glossary entry should be scannable in five seconds; an ADR should fit on one screen.
- **Record only real decisions.** Write an ADR when a choice constrains future work (data model, auth model, storage engine, API contract, build architecture). Skip trivial style or one-file choices.
- **Preserve history.** Never silently overwrite an accepted ADR's decision; instead, add a new ADR that supersedes it and update the old ADR's status to `Superseded by ADR-NNNN`.

## Part 1: Maintaining `GLOSSARY.md`

### When to Update
- Two similar terms get confused in tickets, PRs, or code (e.g., "Workspace" vs. "Organization", "Account" vs. "Customer").
- A new domain concept is introduced in schema, API, or UI.
- Existing terminology is renamed or deprecated.

### Format

Keep `GLOSSARY.md` at the repository root as a single flat Markdown table sorted alphabetically by Term:

```markdown
# Glossary

Shared domain terms used across code, APIs, and documentation.

| Term | Meaning | Do not confuse with | Code pointer |
| --- | --- | --- | --- |
| Workspace | Top-level billing and membership container for a team. | Project (lives inside a Workspace) | `src/models/workspace.ts` |
```

Rules for entries:
- **Meaning:** One plain sentence; no circular definitions.
- **Do not confuse with:** Name the closest look-alike term and the distinction (or `—` if none).
- **Code pointer:** One primary file path or symbol where the concept is defined.

## Part 2: Writing Architecture Decision Records (`docs/adr/`)

### File Naming
1. Check existing files in `docs/adr/` to find the next 4-digit sequence number (`0001`, `0002`, ...).
2. Name the file `docs/adr/NNNN-<kebab-case-slug>.md` (for example, `docs/adr/0004-use-postgres-advisory-locks.md`).

### Inline ADR Template

```markdown
# ADR-NNNN: <Short Decision Title>

- **Status:** Proposed | Accepted | Superseded by ADR-XXXX | Deprecated
- **Date:** YYYY-MM-DD

## Context
<2–4 sentences describing the problem, constraints, and forces that required a decision.>

## Decision
<Clear statement of what was chosen and where it applies in the codebase.>

## Alternatives Rejected
- **<Alternative A>:** <Why it was not chosen>
- **<Alternative B>:** <Why it was not chosen>

## Consequences
- **Positive:** <What becomes easier or safer>
- **Tradeoffs / Costs:** <What becomes harder, slower, or more constrained>

## Revisit Trigger
<Specific, observable condition under which this decision should be reconsidered — e.g., traffic threshold, new product requirement, or dependency deprecation.>
```

## Workflow

1. Check if `GLOSSARY.md` and `docs/adr/` already exist; follow any existing numbering or formatting conventions if present.
2. Draft the glossary additions/edits or new ADR, grounding all code pointers in actual repository files.
3. Show the proposed diff to the user for quick confirmation (especially ADR status: `Proposed` vs. `Accepted`).
4. Write the files and suggest linking `GLOSSARY.md` and `docs/adr/` from `AGENTS.md` or `replit.md` if they are not already referenced there.
