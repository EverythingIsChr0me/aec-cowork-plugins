# Evidence status rules

## Evidence status

| Status | Use when |
| --- | --- |
| `Evidenced` | A cited record shows the result as recorded (for example "Pass"), with a date and record reference. Quote the result. |
| `Result missing` | A test is listed as performed or required but the result field is blank or no record is supplied. Never treat as a pass. |
| `Failed` | The record shows a failed step or result. Link the deficiency. |
| `Not started` | The plan requires the test but there is no test date, or the procedure is not approved. |
| `Unclear` | The register and the field record disagree, the sheet is unsigned or unwitnessed where the plan requires a witness, or the record is unreadable. |

## Deficiency rules

- Status is copied from the issue log. Do not close, reopen or re-rate an issue on your own.
- Record the back-check evidence the log cites. "Closed" with no back-check evidence is reported as
  `Closed - back-check not recorded`.
- A failed test step with no issue ID is a gap; ask who will log it.

## Severity

| Situation | Severity |
| --- | --- |
| Functional test with no recorded result, conflicting result, or failed life-safety or critical system test | 1 Critical |
| Open deficiency; procedure not approved; O&M manual missing | 2 Major |
| Training scheduled but not recorded; minor record metadata gaps | 3 Minor |
