# Civil Engineering for Cowork

For civil engineers, designers and project staff. It covers jurisdiction screening, plan review, grading, markup standards and some personal productivity tools. Several skills build small interactive apps that open in your browser.

## Skills

| Skill | Use it to | Try saying |
| --- | --- | --- |
| AHJ screening (`civil-ahj-screening`) | Compare up to three California jurisdictions' requirements for a project, citing every threshold. | *Screen Solano County for a 4-acre self-storage project.* |
| Caltrans plan review (`civil-caltrans-plan-review`) | Review plan sheets against a checklist, or triage an agency comment letter into a response matrix. | *Triage this comment letter and draft a response matrix.* |
| PDF markup standards (`civil-pdf-markup-standards`) | Get the firm's standard callouts, or build a browser-based markup tool for a PDF sheet. | *Give me our standard callouts for a curb and gutter revision.* |
| Site grading viewer (`civil-site-grading-viewer`) | Build an interactive 3D grading and drainage viewer from survey points, with cut and fill. | *Make a 3D grading viewer from these survey points.* |
| Project dashboard (`civil-project-dashboard`) | Build a personal dashboard from your own email, Teams, files and tasks. | *Build my project dashboard from the last two weeks of email and Teams.* |
| Timesheet tracker (`civil-timesheet-tracker`) | Draft your own timesheet from your Microsoft 365 activity, with evidence for each line. | *Draft my timesheet for yesterday.* |
| Utilization planner (`civil-utilization-planner`) | Project your year-end utilization and test time-off scenarios. | *Where will I end the year?* |

Full prompts are in the [prompt library](../prompts.md#civil-engineering).

### Prototype skills

Three more Civil skills are [prototypes](prototypes.md#civil-engineering-3-more-skills) that haven't been run live yet: jurisdiction plan review against an issued checklist, transportation study briefs and drainage report review. They're included only in `--scope roadmap` and `--scope full` builds.

## See it work

The [utilization planner example](../../examples/utilization-planner/README.md) uses a pasted timesheet grid.

## What it won't do

- Seal, stamp or certify plans.
- Size detention basins or other design elements. The grading viewer is a screening aid.
- Invent Caltrans standard plan numbers or agency thresholds. Anything it can't cite is marked "not found, confirm with AHJ".
- Look at anyone else's email, timesheet or utilization. The dashboard, timesheet and utilization skills work only with your own data.

## Sample files

[`samples/legacy/civil`](../../samples/legacy/civil) has survey points, a utilization grid, an AHJ request and an agency comment letter. The dashboard and timesheet skills use your own Microsoft 365 data, so they have no sample files.
