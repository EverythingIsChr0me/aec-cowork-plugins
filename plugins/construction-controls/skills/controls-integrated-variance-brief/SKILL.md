---
name: controls-integrated-variance-brief
description: Joins supplied construction-stage baseline and current cost exports, time-schedule exports and the change log by WBS for one common reporting date into a single variance brief - baseline, current, delta, metric, linked change, source-reported cause, evidence, corrective action, owner and unresolved reconciliation. Separates budget deviation from earned-value CV and SV; monetary SV is never days late. Use for "monthly project controls variance report", "integrated cost and schedule variance by WBS", "tie the change log to WBS variances". Do NOT use for estimate basis, quantity x rate or quote reconciliation - use controls-estimate-cost-review. Do NOT use for a time-schedule update alone - use controls-timeline-update-review. Do NOT use for one proposed change - use aec-change-order-analysis. Do NOT use for a personal project or pursuit dashboard - use civil-project-dashboard. If the user only says "review the variance" without cost and schedule exports, ask which work object and reporting date they mean.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: construction-controls
---

# Integrated variance brief

## Purpose

Give the project controls reviewer one cited brief that joins cost, time
schedule and change evidence by WBS for a single reporting date, shows what
moved and by how much, links each movement to a logged change where the
sources link it, and keeps every unjoined, unexplained or unsupported item
visible as unresolved reconciliation. The brief reports; it does not assign
causation, delay entitlement, earned value or blame.

## Before you start

1. Read `references/firm-profile.md` (currency, numbering, glossary),
   `references/professional-guardrails.md`, `references/output-conventions.md`
   and `references/data-boundaries.md`, and follow them throughout.
2. Read `references/variance-metric-definitions.md` for metric definitions,
   join rules and status vocabulary.
3. If a role template applies (see *Role templates*), read it and add its
   required outputs.

## Inputs

| Input | Required? | If missing |
| --- | --- | --- |
| Cost export: WBS, baseline budget, current budget, actual cost, forecast, reporting date, currency | Required | Stop and ask for it. |
| Time-schedule export: activity ID, WBS, baseline and current dates, status date; planned value (PV) and earned value (EV) only if the source has them | Required | Report cost-only deltas; mark schedule fields `Not supplied`; result is `Incomplete - critical input missing`. |
| Change log: change ID, status, amount, days, WBS | Required for change linkage | Mark every delta `Change linkage not checked`. |
| WBS/activity/cost-code crosswalk | Required to join | Join only rows with the same WBS code in both exports; list the rest as unjoined. |
| Common reporting date and currency | Critical | If exports carry different dates or currencies, do not join them; report the conflict. |

## Workflow

1. **Inventory.** List every export, its reporting or status date, currency
   and row count in the input-coverage ledger.
2. **Date and currency gate.** Compare the cost reporting date, the schedule
   status date and the change log cut-off. If they differ, or currencies
   differ or are missing, stop the join: report each date, mark the brief
   `Incomplete - critical input missing` and list per-export facts only. Do
   not shift, prorate or assume a common date.
3. **Join.** Use the crosswalk to join cost rows, activities and changes by
   WBS. Record unjoined rows and changes with no WBS as unresolved
   reconciliation. Do not guess a WBS from a description.
4. **Deltas.** For each WBS, compute baseline, current and delta for budget,
   forecast and finish dates. Name the metric and unit on every number
   (currency, calendar days). A date delta comes only from supplied dates.
5. **Earned-value metrics.** Compute CV = EV - AC and SV = EV - PV only where
   EV, PV and AC are all supplied for the same WBS and date. State SV in
   currency. Never convert SV to days and never derive EV or percent complete
   from cost, dates or narrative.
6. **Change linkage.** Match logged changes to WBS deltas by the WBS the log
   or crosswalk gives. Show the part of each delta the linked changes explain
   and the remainder as unreconciled. Offsetting changes that net to zero
   reconcile; say so.
7. **Cause and action.** Quote any cause the sources report and label it
   `Source-reported`. If none is stated, write `Not stated in the documents
   provided`. Corrective actions are `Suggestion` unless a source records
   them; owners come only from the sources.

## Output

Follow `references/output-conventions.md` and produce, in order:

1. **Summary** with the reporting date, currency and headline result.
2. **Metric definitions** table: metric, formula, unit, data source.
3. **Integrated variance register**: ID, WBS, metric, baseline, current,
   delta, unit, linked change, source-reported cause, evidence class,
   impact, proposed corrective action, owner, reconciliation status, source.
4. **Unresolved reconciliation**: ID, item (row, change or date), issue,
   what is needed, who should supply it.
5. **Input coverage** ledger, **Open questions / assumptions**, **Sources
   reviewed**, then the footer
   `Draft for professional review - not a professional determination.`

Reconciliation status: `Reconciled`, `Partly reconciled`, `Unreconciled`,
`Unjoined`, `Not checked`.

## Boundaries

- Never infer earned value, percent complete, causation, responsibility or
  delay entitlement; never call a delay excusable or compensable.
- Never present monetary SV, budget deviation or CV as days late.
- Missing join, date or baseline evidence makes the brief incomplete; it
  does not justify an invented cause or link.
- Estimate basis, quantity x rate or quote reconciliation: hand off to
  `controls-estimate-cost-review`.
- Time-schedule update review without cost: hand off to
  `controls-timeline-update-review`.
- One proposed change: hand off to `aec-change-order-analysis`.
- Personal project or pursuit dashboard: belongs to `civil-project-dashboard`
  for its authorized audience. Do not reproduce that dashboard here.
- Never approve a change, payment or forecast.

## Role templates

- Project controls specialist (request mentions earned value, CV, SV,
  control account, WBS crosswalk or monthly controls report):
  `references/roles/project-controls-specialist.md`.

## Quality checks

- One reporting date and one currency, or no join and an incomplete result.
- Every number names its metric and unit; SV and CV are in currency.
- No EV, PV or percent complete appears that a source did not supply.
- Every logged change is linked to a WBS or listed as unresolved.
- Every WBS delta is reconciled, partly reconciled or listed as unresolved.
- Causes are quoted and attributed or marked not stated.
