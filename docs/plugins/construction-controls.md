# Construction Ops for Cowork

Shown in Cowork as **Construction Ops for Cowork**. Its full name is Construction Controls for Cowork.

For inspectors, resident engineers, superintendents, estimators, schedulers, project controls specialists and document controllers. It drafts the field, change, cost, schedule and document-control work that fills a construction week.

## Skills

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Submittal review (`aec-submittal-review`) | Check a submittal against the spec section and drawings and recommend an action code. | *Review this fan submittal against the spec and the M-601 schedule.* |
| Change order analysis (`aec-change-order-analysis`) | Test a PCO for scope, entitlement under the supplied contract, price and time, with negotiation points. | *Is PCO-017 a change, is the price reasonable and is the time supported?* |
| Daily report (`aec-daily-report`) | Turn field notes into a structured daily report, flagging possible RFIs and change notices. | *Turn my field notes for today into the daily report.* |
| Safety JHA (`aec-safety-jha`) | Draft a job hazard analysis and a five-minute toolbox talk for an activity. | *Write a JHA and toolbox talk for the Level 2 slab coring.* |
| Punch and closeout (`aec-punch-closeout`) | Merge punch walks into one log by room and trade, and build a closeout tracker. | *Merge these two punch walks and build the closeout tracker.* |
| Estimate review (`controls-estimate-cost-review`) | Check estimate math and rates, compare revisions and quotes, and brief variance against budget. | *Check the Rev B estimate math and compare it with Rev A and the quote.* |
| Schedule update review (`controls-timeline-update-review`) | Compare a schedule update with the baseline: moved milestones, date and logic problems, narrative check. | *Review update 02 against the baseline.* |
| Document register (`controls-document-register`) | Build a current, superseded and missing document register and a transmittal checklist. | *Build the document register from this list and transmittal log.* |
| Integrated variance brief (`controls-integrated-variance-brief`) | Join cost, schedule and change exports by WBS into one monthly variance brief. | *Build the October variance brief by WBS.* |

Full prompts are in the [prompt library](../prompts.md#construction-ops).

## See it work

The [estimate review example](../../examples/estimate-review/README.md) has a two-revision estimate with planted errors, a quote in different units and a budget export.

![Cowork reviewing a construction estimate](../../assets/screenshots/estimate-review-result.png)

## What it won't do

- Approve payment, certify safety or certify a submittal.
- Decide whether a contractor is entitled to more time or money. It quotes the contract clauses you supply and lists the evidence; it never gives a legal opinion.
- Report critical path or float values that aren't in your schedule export.
- Send transmittals or change documents. It drafts; you send.

## Sample files

[`tests/fixtures`](../../tests/fixtures) has a synthetic input set for each skill, under the skill's name.
