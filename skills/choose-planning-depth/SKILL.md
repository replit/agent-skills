---
name: choose-planning-depth
description: Assess the scope, reversibility, and uncertainty of a proposed engineering change and recommend the right starting planning depth with one concrete next step. Use at the start of a request when you are unsure whether to code immediately, write a quick plan, draft a formal Change Contract, or plan across multiple sessions. Not for writing the full plan itself (use ticket-to-plan, change-contract, or staged-planning).
---

# Choose Planning Depth

Match planning overhead to the real risk of the change so small fixes move fast and high-risk or multi-PR initiatives get the right structure up front.

## Operating Rules

- **Inspect briefly before triaging.** Spend 30–60 seconds checking the touched area of the repository so your recommendation is grounded in actual code complexity, not guesswork.
- **Recommend one clear path.** Do not dump four options and ask the user to sort them out—pick the lightest depth that safely manages the risk, explain why in 2–3 lines, and propose the single next step.
- **Stay standalone.** If the recommended next skill is installed, name it; otherwise proceed directly with the inline steps described below.

## Triage Rubric

Evaluate the request across four signals:

| Signal | Low | Medium | High |
| --- | --- | --- | --- |
| **Scope** | 1–3 files, single module | 4–15 files, 1 PR | Multiple modules/PRs or >1 session |
| **Reversibility** | Trivial revert (`git revert`) | Moderate (config/UI/internal API) | Hard (DB migration, public API, billing, auth) |
| **Uncertainty** | Clear requirements & known pattern | Some product or edge-case ambiguity | Unknown architecture, vendor, or UX feasibility |
| **Stakeholders** | Author only | Author + PR reviewer | Cross-team or domain-owner sign-off needed |

## Planning Levels

1. **Level 0 — Go Straight to Implementation**
   - *When:* Low scope, easy revert, zero ambiguity (e.g., typo, copy change, obvious one-file bug fix with a clear repro).
   - *Next step:* Implement directly, run local tests, and open a draft PR (or use `implement-ticket` if installed).

2. **Level 1 — Quick Ticket Plan**
   - *When:* Single PR with moderate scope or a few unresolved product/technical questions.
   - *Next step:* Inspect the affected files, resolve unknowns in one compact batch, and confirm a short plan before coding (use `ticket-to-plan` if installed, or draft Goal / Files / Edge Cases / Verification inline).

3. **Level 2 — Formal Change Contract**
   - *When:* Medium-to-high risk or hard-to-reverse single-PR change where humans and Agent must agree on exact observable behaviors and runnable verification commands before coding (migrations, permissions, billing, public APIs).
   - *Next step:* Author a one-page versioned Change Contract under `docs/change-contracts/` pairing Agreement with Proof (use `change-contract` if installed, or write the Agreement/Proof document directly).

4. **Level 3 — Multi-Session Milestone Plan**
   - *When:* Initiative spans multiple PRs, multiple sessions, or parallelizable workstreams.
   - *Next step:* Break the work into sequenced phases with entry/exit criteria and handoff checkpoints (use `staged-planning` if installed, or maintain a phased plan in your connected tracker or a committed file under `docs/plans/` and break approved phases into tickets).

### Special Pre-Planning Detours
- **Unproven UX or technical feasibility?** Run a short disposable spike first (`prototype` or `technical-research`).
- **Multiple competing system designs?** Compare 2–3 architectural options before committing (`architecture-design`).
- **Cross-team or security/data sign-off required?** Prepare a decision brief and per-owner sign-offs first (`align-decisions`).

## Output Format

Keep the triage output compact:
1. **Assessment:** One short table or 4 bullets (Scope, Reversibility, Uncertainty, Stakeholders) grounded in what you saw in the repo.
2. **Recommended Depth:** Level 0 / 1 / 2 / 3 (plus any detour if applicable) and a 1–2 sentence rationale.
3. **Next Step:** One concrete action to take immediately upon user confirmation.
