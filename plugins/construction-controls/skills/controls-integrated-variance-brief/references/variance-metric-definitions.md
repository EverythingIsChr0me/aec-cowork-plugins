# Variance metric definitions and join rules

## Metrics

| Metric | Formula | Unit | Requires |
| --- | --- | --- | --- |
| Budget deviation | Current budget - baseline budget | Currency | Cost export |
| Forecast variance | Forecast at completion - current budget | Currency | Cost export |
| Total cost delta | Forecast at completion - baseline budget | Currency | Cost export |
| Finish date variance | Current finish - baseline finish | Calendar days | Schedule export dates |
| Cost variance (CV) | EV - AC | Currency | Supplied EV and AC, same WBS and date |
| Schedule variance (SV) | EV - PV | Currency | Supplied EV and PV, same WBS and date |

- Budget deviation is a change to the budget. CV and SV are earned-value
  measures. Never label one as the other.
- SV is money, not time. A negative SV does not mean the work is a number of
  days late; finish date variance comes only from supplied dates.
- Do not compute CPI, SPI, percent complete or EV from actual cost, dates or
  narrative. Report a source's stated indices with attribution only.
- Use the sign convention above: negative CV or SV is unfavorable; positive
  deltas on cost are increases.

## Join rules

1. Reporting date of the cost export, status date of the schedule export and
   change-log cut-off must be equal, unless the user states a documented
   tolerance. Otherwise: no join, brief is incomplete.
2. Currency must be stated and identical across cost exports and the change
   log.
3. Join only on WBS codes present in the crosswalk or identical in both
   exports. Never map by description similarity.
4. A change with no WBS, or a WBS absent from the crosswalk, is `Unjoined`.
5. Linked changes explain a delta only up to their logged amounts; the rest
   is unreconciled.

## Evidence classes in the register

`Observed in source` for exported values, `Source-reported interpretation`
for narrative causes, `Suggestion` for corrective actions you propose,
`Assumption` only when stated in *Open questions / assumptions*.
