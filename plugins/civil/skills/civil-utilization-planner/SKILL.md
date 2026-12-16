---
name: civil-utilization-planner
description: Builds a personal utilization planner from the user's own timesheet or UT Planner data. Parses pasted calendar or timesheet grids (tab-separated text, CSV or Excel), actuals to date, planned PTO and the firm holiday calendar, then computes utilization by period, the chargeable hours needed in each remaining period to hit the target, and projected year-end and next-year utilization. Compares up to three time-off scenarios, adds overtime what-ifs and a target sensitivity table, and shows the formula and inputs behind every number in an interactive HTML planner plus an Excel workbook. Use for "am I on track for my utilization target", "how many chargeable hours do I need per period", "what happens to my UT if I take two weeks off in August", "project my year-end utilization", "paste my UTPlanner data and plan the rest of the year". Do NOT use for drafting a daily timesheet from mail and meetings - use civil-timesheet-tracker; for a project status dashboard - use civil-project-dashboard.
license: MIT
metadata:
  version: "1.0.0"
  author: Civil Engineering for Cowork
  category: civil-engineering
---

# Utilization planner

## Purpose

Give the user a clear, reproducible answer to "where will my utilization
land, and what do I need to charge from here to hit the target?" - including
what a vacation or a holiday-heavy month does to it. This is the user's own
planning aid. It is not a performance evaluation, a commitment to a manager
or a comparison with anyone else.

## Before you start

1. Read `references/firm-profile.md` (perspective and the `utilization`
   block: `target_percent`, `standard_hours_per_week`, `fiscal_year`,
   `period`, `holidays_source`, `chargeable_definition`),
   `references/professional-guardrails.md`,
   `references/output-conventions.md` and
   `references/cowork-app-conventions.md`.
2. Read `references/utilization-math.md` for the definitions, formulas and
   a worked example. Use those formulas exactly and show them in the output.
3. Collect inputs. Ask once, in a single message, only for what is missing:
   - **Actuals to date** - pasted UT Planner calendar data, a timesheet
     grid or an export, by period or by week, with charge codes.
   - **Holidays** - from `utilization.holidays_source`. Never assume a
     holiday list. If none is supplied, compute with zero holidays, label
     every affected number "holidays not supplied" and ask for the calendar.
   - **Planned PTO** - dates or hours, and whether any is tentative.
   - **Denominator basis** - whether the firm measures utilization against
     standard hours or available hours (see the reference). If unknown,
     report both, named, and list the question for the user's manager or
     finance contact.
   - **Forecast basis** for remaining periods - the user's planned
     chargeable hours, or their year-to-date rate (default).
4. Perspective: for a consultant, chargeable means billable to client
   project numbers. For an OWNER perspective (for example, Caldova), use the
   profile's `chargeable_definition` wording (capital-chargeable hours for
   labor capitalization planning, not billing) throughout.

## Steps

1. **Parse the paste.** Accept tab-separated text copied from a web grid,
   CSV, or Excel. Detect the header row, date or period columns, charge
   code rows and totals rows (exclude totals from sums, then reconcile
   against them). Normalize dates to the profile's `date_format`. Rows you
   cannot read go to *Could not read* with the raw text.
2. **Classify every charge code** as chargeable or non-chargeable using
   `utilization.chargeable_definition`. Codes you cannot classify are listed
   for the user to confirm; until they do, treat them as non-chargeable and
   say so.
3. **Build the period calendar** for `utilization.fiscal_year` at
   `utilization.period` granularity: start, end, working days (Monday to
   Friday), standard hours, holiday hours, PTO hours and available hours,
   per `references/utilization-math.md`. Mark each period Actual, Partial
   or Forecast based on the as-of date.
4. **Compute year-to-date utilization** on the chosen basis (or both),
   with chargeable hours, non-chargeable hours and the denominator shown.
5. **Compute required hours.** Annual chargeable hours needed at
   `utilization.target_percent`, minus chargeable to date, spread across
   remaining periods in proportion to each period's available hours. Show
   per period: required hours, required hours per working day, and required
   as a percent of available hours. If any period needs more than its
   available hours, show the overtime required and say the target is not
   reachable at standard hours.
6. **Project year-end** from actuals plus the forecast basis. Show the
   projected utilization and the gap to target in points and hours.
7. **Project next year** using next year's working days, the supplied
   holiday calendar for that year (or "holidays not supplied"), planned PTO
   and an assumed rate (default: projected year-end rate). Label it an
   estimate.
8. **Scenarios.** Let the user define up to three scenarios, each a set of
   PTO blocks added or removed (and optional overtime). Recompute required
   hours and projected year-end for each, side by side with the base case.
9. **Sensitivity.** Required hours per remaining period and per working
   day at target - 5, target and target + 5 points.
10. **Overtime what-if.** Add X chargeable hours per week for N weeks and
    show the effect on projected year-end and on required hours.
11. **Build the planner app**, then the written summary and the workbook.

## Outputs

Produce, following `references/output-conventions.md`:

1. **Summary** - as-of date, basis used, YTD utilization, projected
   year-end, target, gap, and required chargeable hours per remaining
   period and per working day.
2. **Inputs** - columns: ID, input, value, units, source (paste, file and
   row, or profile key).
3. **Period table** - columns: Period, Start, End, Working days, Standard
   hrs, Holiday hrs, PTO hrs, Available hrs, Chargeable hrs, Non-chargeable
   hrs, UT standard basis (%), UT available basis (%), Required chargeable
   hrs, Status (Actual / Partial / Forecast), Source.
4. **Scenario comparison** - columns: Scenario, PTO change (hrs), Overtime
   (hrs), Projected year-end UT (%), Gap to target (pts), Required hrs per
   remaining period, Required hrs per working day, Reachable at standard
   hours (Y/N).
5. **Sensitivity** - columns: Target (%), Annual chargeable needed, Still
   needed, Per remaining period, Per working day.
6. **Formulas used** - each formula in words with the inputs substituted.
7. *Could not read*, *Open questions / assumptions*, *Sources reviewed* and
   the footer, plus the line: "Planning aid for your own use - not a
   performance measure."

Files: the HTML planner and an Excel workbook with sheets Inputs, Periods,
Scenarios, Sensitivity and Formulas (header row frozen, filters on, formulas
live in the cells so the user can audit them).

### Planner app

Build per `references/cowork-app-conventions.md`:

- Header: target, basis, fiscal year, period type, as-of date.
- Period table with Actual, Partial and Forecast rows styled distinctly
  (pattern plus color); editable forecast chargeable hours per period.
- PTO editor: add, edit or remove PTO blocks by date range and hours per
  day; holidays shown but locked to the supplied calendar.
- Scenario tabs (Base plus up to three); side-by-side comparison bar chart
  of projected year-end against the target line, drawn in SVG.
- Cumulative chart: actual and projected cumulative chargeable hours vs the
  hours needed for target.
- Sensitivity and overtime what-if controls (sliders with typed inputs).
- Every computed cell shows its formula and inputs on hover or focus.
- Export CSV and JSON; Import JSON; edits stored in `localStorage`.

## Quality bar

Before answering, check:

- Every number traces to an input or a formula shown in the output.
- Holidays come only from a supplied calendar, or are marked not supplied.
- The basis (standard or available hours) is named on every utilization
  figure.
- Period sums reconcile with the pasted totals; differences are explained.
- Required hours are spread by available hours, not evenly, and
  unreachable targets are stated plainly with the overtime needed.
- No colleague names, comparisons, rankings or team averages appear, even
  if the pasted data contains other people's rows; exclude those rows and
  say so.

## Example prompts

- "Here's my UTPlanner calendar copied from the browser. Am I on track for
  the target, and what do I need per period?"
- "Compare three options: two weeks off in July, one week in July and one
  in December, or no summer vacation."
- "If I work 4 extra chargeable hours a week through September, where do I
  end the year?"
- "Project next year's utilization with the holiday calendar I attached and
  three weeks of PTO."
