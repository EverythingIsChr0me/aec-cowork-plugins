# Issue register rules

## Register fields (normalize every exported row)

| Field | Content |
| --- | --- |
| Source file | Export file name and export date as printed (`missing` if absent) |
| Source issue ID | Issue, clash or test-result ID exactly as exported |
| Object IDs | Element, object or GUID values exactly as exported; `Not stated in export` if absent |
| Location | Level, grid, zone, room or coordinates as exported |
| Discipline | Profile discipline code, or the model name the export gives |
| Owner | Assignee or responsible party as exported or from a supplied responsibility matrix |
| Status | As exported (keep the tool's word, for example New, Active, Reviewed, Approved, Resolved) |
| Priority | As exported, else blank |
| Description | Short exported description |

## Register ID pattern

`BIM-###` in order of first appearance, unless the firm profile `numbering` defines one. Carry
forward IDs from a supplied prior register. Keep IDs continuous across batches.

## Matching rules

Merge into one register row only when one of these holds:
1. The same source issue ID appears in two or more exports of the same coordination set.
2. The same pair (or set) of object IDs appears at the same location, even with different issue IDs.

Never merge on description text alone. Rows with the same wording but different object IDs, levels,
grids or rooms are **Related**, not duplicates. Rows without object IDs merge only on rule 1.

## Status handling

- Keep each export's status in the Status column, labelled by file.
- `Status conflict - confirm` when exports give incompatible statuses for the same register row
  (for example, Resolved versus Active or New) or two owners. Show both; never choose one.
- An exported word such as "Approved" or "Resolved" is the tool's status, attributed to the export.
  It is not a professional approval and is not repeated as the assistant's finding.

## Evidence classes

- Observed in source: values copied from an export.
- Source-reported interpretation: a comment by a named role in the export.
- Assumption: any inference (for example, a discipline from a model file name); label it.
- Suggestion: a proposed owner or next step for the coordinator.
