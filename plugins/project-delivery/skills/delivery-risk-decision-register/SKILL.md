---
name: delivery-risk-decision-register
description: Builds or updates a linked project-delivery register of risks, assumptions, issues and decisions during design and construction delivery, from scope, contracts, status reports, meeting records and an existing register. Each entry keeps its project ID, owner, dates, links and cited evidence, in a project or multi-project program view. Use for "update the risk register from this status report", "build a RAID log", "which decisions are agreed or still pending", "roll up open risks across our projects". Do NOT use for formal meeting minutes - use aec-meeting-minutes; for drafting an RFI - use aec-rfi-assistant; for one change's cost or time - use aec-change-order-analysis; for period-wide WBS cost/schedule variance - use controls-integrated-variance-brief; for after-action learning - use aec-lessons-learned; to record agreement nobody stated or assign decision authority - refuse. If the user only says "the log" or "the register" without saying risk, decision, RFI, document or action log, ask which one first.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: project-delivery
---

# Delivery risk and decision register

## Purpose

Give the delivery team one linked register of risks, assumptions, issues and
decisions in which every entry traces to a supplied document, every owner and
date comes from the source, and a suggestion or tentative remark is never
recorded as an agreed decision.

## Before you start

1. Read `references/firm-profile.md`, `references/professional-guardrails.md`,
   `references/output-conventions.md` and `references/data-boundaries.md` and
   follow them throughout.
2. Read `references/register-template.md` for columns, the decision-state
   tests and the exception types.
3. Select a role template from `## Role templates` if the request signals one,
   and add its required outputs.

## Inputs

| Input | Required? | If missing |
| --- | --- | --- |
| Project ID and name (one per project in a program view) | Required | Ask. Items without a project ID go to the unassigned list; never guess. |
| Status date of the update | Required (critical) | Mark the result "Incomplete - critical input missing"; do not judge any item overdue. |
| Existing register (export or table) | Optional | Start a new register and say so. Keep existing IDs exactly when supplied. |
| Status reports, meeting records, correspondence | At least one required | Ask for them; a register cannot be built from the prompt alone. |
| Scope and contract excerpts | Optional | Do not infer decision authority or notice rules; list as an open question. |

## Workflow

1. **Fix the frame.** Record project ID(s), status date, register revision and
   every source with its date. If two sources give different status dates,
   show both and ask.
2. **Load the existing register** row by row. Never renumber, merge or delete
   an existing ID. New entries take the next free ID in the same series.
3. **Extract candidate entries** from each source and classify each as Risk
   (uncertain future event), Assumption (stated basis taken as true), Issue
   (event that has occurred) or Decision (stated choice). Cite each.
4. **Apply the decision-state tests** in `references/register-template.md`.
   `Agreed - recorded` needs an explicit statement of agreement or direction by
   a party the source shows acting for the deciding organization, plus any
   written confirmation the contract requires. "We could consider", "we
   should", "maybe", "let's look at" and an unanswered proposal are
   `Proposed - not agreed`. Never upgrade a decision because it seems sensible.
5. **Keep owners and dates as stated.** A blank owner stays `TBD - not stated in
   source`. Do not assign an owner, approver or decision authority yourself; a
   suggested owner role may appear only in the Suggestions section.
6. **Link entries** only where a source states or clearly shows the connection
   (risk to assumption, issue to the risk it realized, decision to the issue it
   resolves). Mark an inferred link **Inference** and give its basis.
7. **Find exceptions**: likely duplicates (keep both IDs, propose a merge for
   review), missing owner, missing project ID, review date before the status
   date on an open item, conflicting values between sources, and decisions
   recorded in one source but contradicted in another. A closed item with
   cited closure evidence is not an exception.
8. **Build the views.** Project view: the full register. Program view: one
   block per explicit project ID, plus an unassigned list. Sum or compare
   values across projects only when unit, currency and basis are stated and
   identical; otherwise list them per project and say they were not aggregated.
9. **Write suggestions** separately and label them **Suggestion**. They are
   for the reviewer and never enter the register as decisions or owners.
10. Run the quality checks, then add the input-coverage ledger, open
    questions, sources reviewed and the footer.

## Output

Follow `references/output-conventions.md`, in this order:

1. **Title and summary** - project ID(s), status date, counts by type and
   status, decisions agreed versus proposed, critical gaps.
2. **Register** - columns from `references/register-template.md`: ID, project
   ID, type, title, owner, raised, review or due date, status, decision state
   (decisions only), linked IDs, evidence class, source.
3. **Decision log** - decision ID, statement as recorded, decision state,
   decided by (as stated), date, confirming evidence, source.
4. **Register exceptions** - ID, exception type, detail, both values where
   conflicting, proposed reviewer action, source.
5. **Program view** (more than one project only) - counts per project ID,
   per-project values with unit, currency and basis, unassigned-project items,
   and a statement of what was not aggregated and why.
6. **Role additions** from the selected role template.
7. **Suggestions (for reviewer, not recorded)**.
8. **Input coverage**, **Open questions / assumptions**, **Sources reviewed**,
   and the footer `Draft for professional review - not a professional determination.`

When the user asks for a file, produce an Excel workbook with sheets Register,
Decisions, Exceptions and Program, header row frozen and filters on.

## Boundaries

- Refuse to record agreement that no source states, to back-date a decision,
  to assign decision authority or to change an owner without source evidence.
  Offer the compliant alternative: record it as `Proposed - not agreed` and
  add a question for the party who can confirm it.
- Contract entitlement, notice and liability questions: cite the clause and
  route to contract counsel or the contract administrator.
- Formal minutes of a meeting - aec-meeting-minutes. Drafting an RFI for an
  issue - aec-rfi-assistant. One proposed change's scope, cost or time -
  aec-change-order-analysis. Period-wide WBS cost and schedule variance -
  controls-integrated-variance-brief. After-action learning -
  aec-lessons-learned. Name the skill in one line and continue only with
  register work.
- Do not rate likelihood or impact unless the source does; do not invent
  exposure values, contingency amounts or probabilities.
- Do not rank or monitor individuals; an owner is recorded only as the
  accountable party for an entry.

## Role templates

- Project engineer - signals: "project engineer", technical issues, RFI or
  submittal follow-up. File `references/roles/project-engineer.md`.
- Project manager - signals: "project manager", owner gaps, escalation,
  decisions needed from the client. File `references/roles/project-manager.md`.
- Program manager - signals: "program", "portfolio", several project IDs,
  rollup. File `references/roles/program-manager.md`.
- Design manager - signals: "design manager", design decisions, affected
  drawings or deliverables, design freeze. File `references/roles/design-manager.md`.
- Construction manager - signals: "construction manager", site, look-ahead,
  permits, field activities. File `references/roles/construction-manager.md`.

## Quality checks

- No entry is `Agreed - recorded` without a cited explicit agreement; every
  tentative remark is `Proposed - not agreed`.
- Every existing ID is present and unchanged; duplicates are flagged, not merged.
- Every owner, date and value traces to a source or reads `TBD - not stated in source`.
- Closed items with cited closure evidence are not flagged.
- Program values from different projects are not summed unless unit, currency
  and basis match and are stated; items without a project ID are not counted
  in any project.
- Input coverage, open questions, sources and the footer are present.
