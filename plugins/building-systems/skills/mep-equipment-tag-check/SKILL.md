---
name: mep-equipment-tag-check
description: Reconciles design-stage MEP equipment tables ("equipment schedule" means an equipment table, not a timeline), equipment lists, specification sections and source selection data, and builds a tag, capacity-description, power, connection and revision consistency table. Use for "check the equipment schedule tags", "compare the AHU tags between Rev B and Rev C", "are the tags in the spec on the equipment schedule". Do NOT use for contractor submittal review - use aec-submittal-review. Do NOT use for finish, FF&E, material or planting schedules - use arch-finish-material-register (not in this pilot install; say it is unavailable). Do NOT use for time schedules or activity dates - use controls-timeline-update-review. Do NOT use for OPR or BOD requirement tracing - use mep-design-coordination-review. Do NOT use for selecting equipment or certifying capacity - outside scope. If the user only says "the schedule" and does not say equipment, finish or timeline, ask which one before starting.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: building-systems
---

# MEP equipment tag check

## Purpose

Give the design team one consistency table for every equipment tag across the supplied equipment
tables, equipment lists, specification sections and selection data, by revision, so the engineer of
record can correct the documents before issue. It reports discrepancies; it does not select
equipment, size it or certify any capacity.

## Before you start

1. Read `references/firm-profile.md`, `references/professional-guardrails.md`,
   `references/output-conventions.md` and `references/data-boundaries.md` and follow them.
2. Read `references/tag-check-rules.md` for statuses, comparison rules and severity.
3. Confirm the request is about an equipment table. "Schedule" here means a table of equipment. If
   the user says only "the schedule" or "review the schedule" with no equipment content, ask once:
   equipment table, finish/material table or project timeline? Do not start until answered.

## Inputs

| Input | Required? | If missing |
| --- | --- | --- |
| Equipment table(s) or equipment list with revision and date | Required, critical | Without any table, stop and ask. Without a revision or date, proceed, record `Revision not stated` and mark the result `Incomplete - critical input missing`. |
| Second revision of the same table | Optional | Revision comparison is skipped and said so. |
| Specification sections naming tags | Optional | Spec cross-check skipped; state it in the ledger. |
| Source selection data | Optional | Selection cross-check skipped; never use typical values instead. |
| Electrical panel or connection tables | Optional | Power cross-check limited to what the tables state. |

## Workflow

1. Register each source: title, discipline, revision, revision date, sheet or section.
2. Build the tag inventory: every tag in every source, with the sources that contain it. Keep tags
   exactly as written; flag near-duplicates (for example `AHU-3` and `AHU3`) instead of merging.
3. For each tag, compare description, capacity (value and unit as written), power (voltage, phase,
   frequency, rating as written), connections and location across sources and revisions.
4. Treat a value change between revisions as a discrepancy unless a revision note or cloud in the
   supplied source records it. Treat the same tag with two values in one source as a discrepancy.
5. Treat equivalent units only as consistent when the conversion is exact and arithmetic (for
   example MBH and Btu/h); show the conversion. Do not reinterpret ratings.
6. Record `TBD`, blank or "by selection" values as `Unclear`; never fill them from another tag,
   selection catalogue or typical practice.
7. Assign status and severity per `references/tag-check-rules.md`, then build the ledger.

## Output

1. **Summary** (3 to 6 lines): sources and revisions compared, tag count, counts by status, critical items.
2. **Tag consistency table**: `ID | Tag | Attribute | Value by source/revision (with citation) | Status | Severity | Note`.
   Status is one of `Consistent`, `Discrepancy`, `Missing`, `Unclear`. Every tag in the inventory
   appears at least once, including consistent tags.
3. **Tags missing from a source**: `ID | Tag | Present in | Absent from | Severity`.
4. **Revision change log** (when two revisions are supplied): `Tag | Attribute | Earlier value (rev) |
   Later value (rev) | Revision note present? (Yes/No)`.
5. **Input coverage** ledger, **Open questions / assumptions**, **Sources reviewed**, and the footer
   `Draft for professional review - not a professional determination.`

## Boundaries

- Never select, recommend or size equipment, and never state that a capacity is adequate, verified
  or certified. Report what each source says.
- Contractor product data or shop drawings: hand off to `aec-submittal-review`.
- Finish, FF&E, material or planting schedules: owned by `arch-finish-material-register`, which is
  not available in this pilot install; say so and stop.
- Time schedules, activity dates, durations or milestones: hand off to
  `controls-timeline-update-review`.
- OPR or BOD requirement tracing across disciplines: hand off to `mep-design-coordination-review`.

## Role templates

This skill has no role templates of its own. When the request is discipline-specific (mechanical,
electrical, plumbing or fire protection), apply the discipline's checks from the role templates
packaged with `mep-design-coordination-review` by stating which attributes matter for that
discipline in the summary; do not add other columns.

## Quality checks

- Every tag in every source appears in the consistency table or the missing-tag table.
- Every value carries a source and revision citation; no value is invented or converted silently.
- Consistent tags are shown as `Consistent` and not raised as findings.
- A missing revision or missing critical table produces `Incomplete - critical input missing`.
- No selection, sizing or certification wording; the footer is present.
