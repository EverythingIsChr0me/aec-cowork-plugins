# Utilization math (civil-utilization-planner)

Use these definitions and formulas exactly. Show each formula, with the
inputs substituted, wherever its result appears. All numbers in the worked
example below are made up and round; they are not firm data.

## Definitions

Profile keys come from the `utilization` block in
`references/firm-profile.md`.

| Term | Definition |
| --- | --- |
| H (hours per day) | `standard_hours_per_week` / 5 |
| Working days | Monday to Friday dates in the period, including holidays |
| Standard hours | Working days x H |
| Holiday hours | Holidays from `holidays_source` that fall on working days x H |
| PTO hours | PTO taken (actuals) or planned (forecast), in hours |
| Available hours | Standard hours - Holiday hours - PTO hours |
| Chargeable hours | Hours to codes that meet `chargeable_definition` |
| Non-chargeable hours | All other hours (overhead, proposal, training, PTO, holiday) |
| UT, standard basis | Chargeable hours / Standard hours |
| UT, available basis | Chargeable hours / Available hours |

Notes:

- Firms differ on the denominator. Ask which one the firm uses. If unknown,
  report both and name the basis on every figure.
- Some firms divide by total hours worked. Use that only if the user says
  so, and rename the figure accordingly.
- Chargeable hours above standard (overtime) count in the numerator. They do
  not add to the standard or available denominators as defined here, so UT
  can exceed 100% in a period.
- The choice of basis changes the effect of PTO. On the available basis, PTO
  lowers both the denominator and the hours needed. On the standard basis,
  PTO removes time to charge but the hours needed stay the same, so PTO
  raises the required rate on the remaining days.

## Formulas

1. Annual hours needed = Target x Annual denominator (standard or available
   hours for the full fiscal year, including planned PTO for the available
   basis).
2. Still needed = Annual hours needed - Chargeable hours to date.
3. Remaining available = Sum of available hours in the remaining periods
   (for a partial period, only the days after the as-of date).
4. Required rate = Still needed / Remaining available. The same rate applies
   to every remaining period.
5. Required hours in period p = Still needed x Available(p) / Remaining
   available. This spreads hours by availability, not evenly.
6. Required per working day = Required hours in p / (Available(p) / H).
7. If Required rate > 100%, the target is not reachable at standard hours.
   Overtime needed = Still needed - Remaining available.
8. Forecast remaining chargeable (default) = YTD rate on the available basis
   x Remaining available. Use the user's planned hours instead when given.
9. Projected year-end UT = (Chargeable to date + Forecast remaining) /
   Annual denominator.
10. Next-year projected UT (standard basis) = Assumed rate x Available(next)
    / Standard(next). On the available basis it equals the assumed rate.

## Worked example (made-up round numbers)

Inputs: 40 hours per week, so H = 8. Fiscal year January to December,
semi-monthly periods, 24 periods. Target 80%. As-of date: end of June.

Full year:

| Item | Hours | Basis |
| --- | --- | --- |
| Working days | 260 days | Calendar |
| Standard hours | 2,080 | 260 x 8 |
| Holiday hours | 80 | 10 holidays x 8 (from supplied calendar) |
| PTO hours | 120 | 15 days x 8 (40 taken, 80 planned) |
| Available hours | 1,880 | 2,080 - 80 - 120 |

Year to date (January to June):

| Item | Hours | Basis |
| --- | --- | --- |
| Standard hours | 1,040 | 130 days x 8 |
| Holiday hours | 40 | 5 holidays x 8 |
| PTO hours | 40 | Taken |
| Available hours | 960 | 1,040 - 40 - 40 |
| Chargeable hours | 768 | From pasted actuals |
| UT, standard basis | 73.8% | 768 / 1,040 |
| UT, available basis | 80.0% | 768 / 960 |

Remaining (July to December): standard 1,040, holidays 40, planned PTO 80,
available 920 hours, which is 115 available days (920 / 8).

Required hours to reach 80%:

| Basis | Annual needed | Still needed | Required rate |
| --- | --- | --- | --- |
| Standard | 0.80 x 2,080 = 1,664 | 1,664 - 768 = 896 | 896 / 920 = 97.4% |
| Available | 0.80 x 1,880 = 1,504 | 1,504 - 768 = 736 | 736 / 920 = 80.0% |

The same person is on track on the available basis and far behind on the
standard basis. This is why the basis must be named.

One remaining period (available basis): 11 working days, 1 holiday, no PTO.
Standard 88, holiday 8, available 80 hours. Required hours = 736 x 80 / 920
= 64.0. Required per working day = 64.0 / (80 / 8) = 6.4 hours.

Projected year-end at the YTD available rate (80.0%): forecast remaining =
0.80 x 920 = 736. Total chargeable = 768 + 736 = 1,504. Projected UT =
1,504 / 2,080 = 72.3% (standard basis) or 1,504 / 1,880 = 80.0% (available
basis).

### Scenario: add two weeks of PTO in August

PTO + 80 hours. Remaining available = 920 - 80 = 840. Annual available =
1,800.

| Basis | Still needed | Required rate | Reachable at standard hours |
| --- | --- | --- | --- |
| Standard | 896 | 896 / 840 = 106.7% | No - overtime needed 896 - 840 = 56 hours |
| Available | 0.80 x 1,800 - 768 = 672 | 672 / 840 = 80.0% | Yes |

### Sensitivity (available basis, base case)

Remaining: 12 periods, 920 available hours, 115 available days.

| Target | Annual needed | Still needed | Average per period | Per working day |
| --- | --- | --- | --- | --- |
| 75% | 1,410 | 642 | 53.5 | 5.58 |
| 80% | 1,504 | 736 | 61.3 | 6.40 |
| 85% | 1,598 | 830 | 69.2 | 7.22 |

The app shows the per-period values spread by available hours (formula 5);
the average column here is only for the example.

### Overtime what-if

4 extra chargeable hours per week for 10 weeks = 40 hours. Projected total
= 1,504 + 40 = 1,544. Projected UT = 1,544 / 1,880 = 82.1% (available) or
1,544 / 2,080 = 74.2% (standard). If the firm divides by total hours worked,
the overtime also enters the denominator and the gain is smaller; say so.

### Next year

Supplied: 261 working days (2,088 standard hours), 11 holidays (88 hours),
20 days planned PTO (160 hours). Available = 2,088 - 88 - 160 = 1,840.
Assumed rate 80%. Chargeable = 0.80 x 1,840 = 1,472. Projected UT = 1,472
/ 2,088 = 70.5% (standard) or 80.0% (available). If the holiday calendar
for next year is not supplied, compute with zero holidays and label the
result "holidays not supplied".

## Parsing pasted grids

- Tab-separated text from a browser grid is the most common input. Split on
  tabs first; fall back to two or more spaces.
- A row is a charge code when its first cells look like a project number,
  phase or overhead name and the rest are numbers or blanks.
- Columns are dates, week-ending dates or period labels. Map each to a
  period in the fiscal year. Blank cells are zero.
- Totals rows and columns are used only to reconcile; report any difference
  over 0.1 hour.
- Rows that belong to other people (for example, a team grid) are excluded
  and the exclusion is stated. Never compute anything for another person.
