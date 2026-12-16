# Traceability rules for OPR, BOD and narratives

## Trace status (one per matrix row)

| Status | Use when |
| --- | --- |
| `Traced` | OPR item, BOD item and narrative response all exist and agree. Wording may differ if the meaning is the same; say so in the row. |
| `No OPR source` | A BOD or narrative requirement cites no OPR item, or cites an OPR ID that does not exist. Ask the owner or commissioning authority whether it is an owner requirement or a design choice. |
| `No BOD response` | An OPR requirement, or part of one, has no BOD item or narrative response. Name the uncovered part (for example, one room type of several). |
| `Conflict` | Two supplied sources give different values, power sources, arrangements or responsibilities for the same item. Show both. |
| `Unclear` | The source defers ("per load list", "by others", "to be determined") or is unreadable. |

## Conflict rules

- Compare like with like: the same tag, room, branch or system. Quote each source's statement.
- A later revision without a stated date or supersession note does not silently govern; record both
  values and ask which revision is current.
- "By others" or an unassigned responsibility between two parties is `Unclear` with an open question
  naming both parties.

## Severity guidance

| Situation | Severity |
| --- | --- |
| Conflict affecting life safety, fire protection, emergency or standby power to critical equipment, isolation or pressurization | 1 Critical |
| Other cross-discipline conflict, OPR requirement without a design response, BOD item without an OPR source | 2 Major |
| Deferred reference list or edition not supplied (record, do not fill) | 2 Major or 3 Minor by consequence |
| Wording or ID inconsistency with the same meaning | 3 Minor |

## Evidence class

Every row is labeled `Observed in source`, `Source-reported interpretation`, `Assumption` or
`Suggestion`, as defined in `data-boundaries.md`.
