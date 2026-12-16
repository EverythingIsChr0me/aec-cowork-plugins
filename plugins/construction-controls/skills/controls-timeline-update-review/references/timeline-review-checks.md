# Timeline review checks

Definitions used by `controls-timeline-update-review`. General scheduling practice guides what to
check; it is never cited as a project requirement.

## Date and logic checks

| Check | Rule | Default severity |
| --- | --- | --- |
| Finish before start | Current finish is earlier than current start on a task. | 2 Major |
| Actual after status date | Actual start or actual finish is later than the status date. | 2 Major |
| Actual finish, not complete | Actual finish present but percent complete below 100. | 3 Minor |
| Missing date | Task has no start or no finish; milestone has neither. | 2 Major |
| Open end - no predecessor | No predecessor and the activity is not the project start milestone. | 2 Major |
| Open end - no successor | No successor and the activity is not the project finish milestone. | 3 Minor |
| Out of sequence | Successor has an actual start before its predecessor's actual finish (finish-to-start only). | 3 Minor |
| Unknown predecessor | Predecessor ID not present in the export. | 2 Major |
| Milestone moved | Contract or key milestone finish later than baseline. | 1 Critical if the source marks it contractual; otherwise 2 Major |
| Narrative conflict | Narrative statement contradicted by exported dates. | 2 Major |

Only finish-to-start relationships can be checked from a predecessor list without lag data. If a
relationship type or lag is not supplied, say so; do not assume one.

## Change types

- **Added / deleted**: activity ID present in only one export.
- **Moved**: same ID, start or finish differs. State the variance in calendar days.
- **Moved, follows logic**: moved by the same amount as a supplied predecessor's finish moved. This is
  a change for the record, not an exception.
- **Renamed**: same ID, different name. Never treat a same-name, different-ID pair as the same activity.

## Float and critical path

- Copy supplied total float, free float or critical flags exactly, with the column name.
- If a value is blank, write "Not supplied". Do not compute it from dates.
- A negative supplied float is reported, not explained.

## Status date rules

- The status (data) date must come from the export header, a cover note or the user. Never use
  today's date, the file date or the latest actual date as a substitute.
- Without it: no percent-complete roll-up, no "on schedule", "ahead" or "behind" statement, and no
  actual-after-status-date check. The ledger says "Incomplete - critical input missing: status date".

## Narrative draft pattern

1. Update number, status date, baseline reference.
2. Completed activities (actual finish dates).
3. Moved milestones with baseline and current dates and calendar-day variance.
4. Exceptions needing the scheduler's response, by ID.
5. Source-reported causes, quoted and attributed; no causation finding.
