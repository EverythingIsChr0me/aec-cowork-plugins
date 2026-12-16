# Tag check rules

## Status

| Status | Use when |
| --- | --- |
| `Consistent` | All sources that state the attribute give the same value, or exact unit equivalents (show the conversion). |
| `Discrepancy` | Two sources or revisions give different values for the same tag and attribute, or one source lists the tag twice with different values. |
| `Missing` | A tag appears in one source (spec, list, selection data, other revision) and not in another that should contain it. |
| `Unclear` | The value is blank, `TBD`, "by selection", illegible, or the revision is not stated. |

## Comparison rules

- Compare values as written, with units. Exact conversions only (1 MBH = 1,000 Btu/h; 1 hp is not
  converted to kW). Never round to make values match.
- A changed value between revisions needs a revision note, cloud or narrative in the supplied
  source; otherwise it is a `Discrepancy` and the reviewer must confirm which value governs.
- Selection data is evidence of a selection, not of the design value; a selection that matches only
  one revision is reported, not used to decide.
- Tag spelling differences (`AHU-3`, `AHU3`, `AHU 3`) are reported as possible duplicates.

## Severity

| Situation | Severity |
| --- | --- |
| Capacity or power discrepancy on equipment serving life safety, critical spaces or the main plant; unexplained capacity change between revisions | 1 Critical |
| Other capacity, power or connection discrepancy; tag missing from the table but present in the spec | 2 Major |
| Description or location wording difference with the same meaning | 3 Minor |
