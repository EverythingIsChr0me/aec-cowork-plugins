# Delivery check rules

## Requirement extraction

- One matrix row per required field, naming rule or revision rule, as written in the supplied
  requirement source. Cite document ID, revision and clause or table row.
- If the source says a field is required "where applicable", record the stated condition; do not
  decide applicability yourself. Add an open question if unclear.
- General knowledge of COBie or ISO 19650 may suggest what to look for, but never becomes a
  requirement unless the supplied source states it.

## Result codes

| Result | Use when |
| --- | --- |
| Delivered | Column present and populated for every applicable row |
| Partially populated | Column present; some applicable rows empty or placeholder |
| Missing | Column absent, or empty for every row of an asset type or set |
| Naming non-conforming to supplied convention | A name fails a field, order, delimiter or code rule |
| Revision mismatch | Register and model export give different revisions for one item |
| Not checkable from inputs | The needed table or column was not supplied or was unreadable |

Placeholders counted as empty: blank, `n/a`, `N/A`, `TBC`, `TBD`, `-`, `0` where a non-zero value is
required by the source. State which placeholders were counted.

## Severity guide (shared scale)

- Critical: a required field missing for a whole asset type, or a revision mismatch on an item in the
  exchange, or the requirement source itself missing.
- Major: partial population, naming failures that break sorting or lookup.
- Minor: isolated naming or formatting exceptions.

## Naming checks

Split each name on the supplied delimiter and test each field in order against the supplied allowed
codes. Report the failing field position and value. Do not propose a corrected name that uses codes
absent from the supplied convention.
