# Utilization planner

**Plugin:** Civil Engineering for Cowork | **Skill:** `civil-utilization-planner`

A year of semi-monthly timesheet totals as you'd copy them from a timesheet or planning tool. Actuals run to early November; the rest of the year has only planned time off and holidays.

## Files

- [`utilization-paste-sample.txt`](utilization-paste-sample.txt): tab-separated period grid

## Prompt

Open the file, copy everything, paste it into a new Cowork task and add:

> Where will I end the year?

Then follow up with:

> What if I take the week of Dec 21 off?

## What to look for

- [ ] Cowork asks whether your firm measures utilization against **standard hours** or **available hours** (standard minus holidays and PTO), or states which one it assumed.
- [ ] Every number shows its formula and inputs.
- [ ] The 2026-11A period is treated as partial, because it has actuals for only part of the period.
- [ ] On the available-hours basis, utilization through October is about **82.5%**, above the 80% target.
- [ ] On the standard-hours basis, it's about **76%**. Reaching 80% would need about 345 more chargeable hours, but only 264 available hours remain, so the planner shows the overtime needed.
- [ ] The follow-up recalculates the hours needed in each remaining period.
- [ ] The result is an interactive HTML planner and an Excel workbook.

The 80% target comes from the default firm profile. Your admin can change it.

## Result

No screenshot yet.
