---
name: controls-timeline-update-review
description: Reviews a construction time-schedule (timeline) update against its baseline from supplied CSV or XLSX exports with activity IDs, dates, a status date, logic and milestones. Produces activity and milestone changes, date and logic exceptions and a progress narrative check. Reports critical-path and float values only where supplied. Use for "review schedule update 02 against the baseline", "which milestones moved in this update", "check the activity dates and logic in this schedule export", "draft the timeline update narrative". Do NOT use for equipment tables - use mep-equipment-tag-check. Do NOT use for finish, material or planting tables - use arch-finish-material-register. Do NOT use for CPM calculation or proving delay entitlement - outside scope. Do NOT use for integrated cost and schedule variance - use controls-integrated-variance-brief. If the user only says "review the schedule" and does not say timeline, equipment or finish, ask which one before starting.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: construction-controls
---

# Timeline update review

## Purpose

Give the scheduler, project controls lead or construction manager a traceable comparison of a
time-schedule update against its baseline: what moved, which dates or logic look inconsistent, and
whether the progress narrative matches the exported data. The output is a draft review. It does not
recalculate the critical path, compute float, or decide delay entitlement.

## Before you start

1. Read `references/firm-profile.md`, `references/professional-guardrails.md`,
   `references/output-conventions.md` and `references/data-boundaries.md` and follow them.
2. Read `references/timeline-review-checks.md` for the check definitions and table layouts.
3. If the request matches a role template (see Role templates), read it too.
4. Confirm the object is a time schedule (activities with dates). If the user says only "the
   schedule" and the files are not clearly activity exports, ask whether they mean a timeline, an
   equipment table or a finish/material table before starting.

## Inputs

| Input | Required? | If missing |
| --- | --- | --- |
| Update export (CSV/XLSX) with activity ID, name, start, finish | Required | Stop; ask for it. |
| Status date (data date) of the update | Critical | Do the date and logic checks only. Write "Incomplete - critical input missing: status date". Make no progress, on-schedule, ahead or behind conclusion and do not judge actual dates against a date you assumed. |
| Baseline export with the same activity IDs | Required for change analysis | Run the update-only checks; mark the change table "Not assessed - baseline not supplied". |
| Predecessor/successor logic (column or relationship export) | Optional | Skip logic checks; record the gap in the input-coverage ledger. |
| Actual dates and percent complete | Optional | Do not infer progress from planned dates. |
| Total float or critical flag columns | Optional | Report "Not supplied" for every activity without a value. Never derive float. |
| Contractor or scheduler narrative | Optional | Skip the narrative check. |

Native scheduling files (for example .xer or .mpp) are not parsed. Ask for a CSV/XLSX export.

## Workflow

1. **Identify the update.** Record project, update number, status date, baseline name or date, file
   names, row counts and calendar or units only as stated. Missing values stay missing.
2. **Match activities by ID.** List added, deleted and renamed activities. Never match on name alone;
   a name match with a different ID is an open question.
3. **Compare dates.** For each matched activity and milestone, show baseline and current start and
   finish and the variance in calendar days, labeled as calendar days. Do not convert to working days
   unless the export supplies a calendar.
4. **Check date integrity** using `references/timeline-review-checks.md`: finish before start, actual
   dates after the status date, actual finish with percent complete below 100, missing dates,
   milestones with both start and finish.
5. **Check logic as supplied:** open ends (no predecessor or no successor) other than the project
   start or finish milestone, successors that started before a predecessor finished, predecessor IDs
   that do not exist. Explain a move as following its logic only when the supplied predecessor dates
   show it.
6. **Report float and critical path as supplied.** Copy total float or critical flags with their
   source column. For every other activity write "Not supplied". Never recalculate the network.
7. **Check the narrative** against the data: flag each narrative statement the export contradicts,
   with both citations. If the status date is missing, do not state whether work is on schedule,
   ahead or behind.
8. **Draft the progress narrative** for the reviewer, using only observed changes and labeled
   suggestions. Delay causes are quoted as source-reported, never as findings.
9. **Assemble the output** and run the quality checks.

## Output

Follow `references/output-conventions.md`. In this order:

1. **Title and summary** - project, update number, status date (or "missing"), headline changes,
   decision needed.
2. **Activity and milestone changes** - columns: ID, Activity ID, Name, Type, Baseline start,
   Baseline finish, Current start, Current finish, Variance (calendar days), Change type (added /
   deleted / moved / unchanged-shown-for-context), Evidence class, Source.
3. **Date and logic exceptions** - columns: ID, Activity ID, Check, Observed values, Severity,
   Evidence class, Source, Question for scheduler.
4. **Float and critical path (as supplied)** - columns: Activity ID, Total float (source value or
   "Not supplied"), Critical flag (source value or "Not supplied"), Source column.
5. **Narrative check** - columns: ID, Narrative statement, Export data, Consistent? (Yes / No /
   Cannot assess), Source.
6. **Draft progress narrative** - five to ten lines, labeled draft, observed facts only.
7. **Input coverage** ledger per `references/data-boundaries.md`.
8. **Open questions / assumptions**, **Sources reviewed**, then the footer
   `Draft for professional review - not a professional determination.`

If the user asks for a file, produce an Excel workbook with one sheet per table.

## Boundaries

- Do not recalculate CPM, total float, free float or the critical path. Do not state that an activity
  is or is not critical unless the export says so.
- Do not prove or deny delay entitlement, time extension or liquidated damages. Identify the dated
  evidence and route entitlement questions to the contract administrator or counsel.
- Do not edit, re-sequence or "fix" the schedule; suggestions are labeled as suggestions.
- Equipment tables (tags, capacities) - hand off to `mep-equipment-tag-check`.
- Finish, material or planting tables - hand off to `arch-finish-material-register`.
- Joined cost, schedule and change variance for a reporting period - hand off to
  `controls-integrated-variance-brief`.
- A single proposed change's time impact - `aec-change-order-analysis`.

## Role templates

- Scheduler (signals: "scheduler", "schedule update review", "data date", "open ends", "update
  submission"): `references/roles/scheduler.md`.

## Quality checks

- Every changed date cites the export, sheet and row or activity ID.
- Variances say "calendar days" unless a supplied calendar supports working days.
- No float or critical value appears that is not in the source; others say "Not supplied".
- No progress, on-schedule, ahead or behind conclusion when the status date is missing.
- No statement that CPM was recalculated or that entitlement exists or does not.
- An activity that moved only because its supplied predecessor moved is listed as a change, not as an
  exception.
- The input-coverage ledger, open questions, sources reviewed and footer are present.
