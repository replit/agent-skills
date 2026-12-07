---
name: align-decisions
description: Prepare and track human domain-owner sign-off on consequential technical, security, data, or product decisions before implementation or during review. Use when a change crosses team boundaries, alters public contracts, or carries high blast radius and needs explicit named-owner approval. Not for solo task scoping (use ticket-to-plan) or recording already-made architectural decisions in git (use glossary-and-decisions).
---

# Align Decisions

Turn an open technical or product decision into a clear decision brief and track explicit sign-off from each required human domain owner before irreversible work proceeds.

## Operating Rules

- **Human approval before external writes.** Always preview the decision brief and proposed review items to the user and get explicit confirmation before creating or updating tickets in any external issue tracker.
- **One review item per domain owner.** Never bundle multiple approvers into a single shared ticket where accountability gets blurred.
- **Record dispositions verbatim.** Only mark a decision approved, approved-with-conditions, or rejected when a human owner has explicitly stated their disposition. Never infer approval from silence.
- **Provider-neutral, durable tracking.** Use the connected issue tracker (Linear, Jira, GitHub Issues, GitLab Issues) when available. When no tracker is connected, default to a committed Markdown file in `docs/decisions/<slug>.md` so multi-session sign-offs survive sandbox resets; use `.scratch/decisions/<slug>.md` only for ephemeral single-session drafts (and check whether `.scratch/` is in `.gitignore` before writing, warning and offering to add it with user approval if missing).

## Workflow

### 1. Identify What Needs Alignment

Check the proposal, diff, or ticket for decisions that require external domain-owner sign-off:
- Public API, webhook, or database schema changes that affect other teams or customers
- Security, authentication, authorization, privacy, or compliance changes
- Billing, pricing, quota, or data-retention impacts
- Infrastructure, deployment topology, or SLA-affecting changes
- Cross-team product or UX trade-offs

Resolve the specific **domain owners** needed and the exact question each owner is being asked to decide:
- Check `CODEOWNERS` (e.g., `.github/CODEOWNERS`, `CODEOWNERS`, or `docs/CODEOWNERS`) to find canonical owners for the touched paths.
- If owners are only given by role (e.g., "Security" or "Data"), ask the user for the exact tracker handles or usernames before creating review items.

### 2. Draft the Decision Brief

Produce a concise, self-contained brief so reviewers can decide without reading a long chat thread:

```markdown
# Decision Brief: <Short Decision Title>

- **Status:** Open for review
- **Requested by:** <Author / Team>
- **Context / Link:** <Ticket, PR, or doc link>
- **Canonical Tracking Location:** <Parent tracker issue URL or committed `docs/decisions/<slug>.md` path>
- **Target decision date:** <Date, if time-sensitive>

## What Is Being Decided
<2–4 sentences stating the exact decision and why it matters now.>

## Options Considered
| Option | Summary | Key Tradeoffs / Risks |
| --- | --- | --- |
| Option 1 (Recommended) | ... | ... |
| Option 2 | ... | ... |

## Impact & Blast Radius
- **Affected systems / teams:** ...
- **Data or migration impact:** ...
- **Reversibility:** <Easy / Moderate / Hard — explain why>

## Required Sign-Offs
| Domain | Owner | Question to Confirm | Disposition |
| --- | --- | --- | --- |
| e.g. Security | @name | Approve token scope expansion? | Pending |
| e.g. Data | @name | Confirm migration window and backfill? | Pending |
```

### 3. Preview and Create Review Items

Show the draft brief and the exact list of per-owner review items to the user before creating anything externally:
- If the user has a connected tracker (Linear, Jira, GitHub Issues, GitLab Issues), propose creating one sub-issue or linked review ticket per domain owner, each containing:
  - Clear title: `Decision review (<Domain>): <Short Decision Title>`
  - Link to the parent issue / PR / decision brief
  - The specific question for that owner and the recommended option
  - Requested response format: **Approve**, **Approve with conditions**, or **Request changes**
- If no external tracker is connected (or the user prefers repo-tracked Markdown), write the brief and sign-off table to `docs/decisions/<slug>.md` so it persists across sessions. Use `.scratch/decisions/<slug>.md` only if the user explicitly wants an untracked single-session draft (first checking `.gitignore` for `.scratch/` and warning/offering to add it with approval if missing).
- Always record the canonical parent tracker URL or `docs/decisions/<slug>.md` path in the summary so future sessions know exactly where to revisit dispositions.

Wait for explicit user approval before publishing any tracker items.

### 4. Revisit and Record Dispositions

When the user returns to check status or record feedback:
1. Read the latest comments or statuses on each review item (or the user's pasted responses).
2. Update the sign-off table with each owner's exact disposition, date, and any conditions.
3. Summarize the current gate status:
   - **Aligned:** All required owners approved (list any conditions that must be verified before release).
   - **Blocked:** List pending owners or unresolved objections and what concrete follow-up is needed.
4. Once a consequential architectural decision is finalized, optionally offer to record it permanently as an ADR in `docs/adr/` (using `glossary-and-decisions` if installed, or writing a short ADR with Context, Decision, Alternatives, Consequences, and Revisit trigger).
