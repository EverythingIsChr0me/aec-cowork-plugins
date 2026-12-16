# Estimate review

**Plugin:** Construction Ops for Cowork | **Skill:** `controls-estimate-cost-review`

Two revisions of a construction estimate for Northgate Clinic Expansion, with the basis of estimate, a subcontractor quote and the October budget report.

## Files

- [`estimate-revA-revB.csv`](estimate-revA-revB.csv): Rev A and Rev B line items
- [`basis-of-estimate-revB.md`](basis-of-estimate-revB.md): assumptions, escalation, contingency and allowances
- [`quote-q-echo-311.txt`](quote-q-echo-311.txt): metal deck supply quote, priced per square (100 SF)
- [`budget-actuals-2026-10.csv`](budget-actuals-2026-10.csv): budget and actuals as of 2026-10-31

## Prompt

> I'm the estimator on Northgate Clinic Expansion. Attached are estimate-revA-revB.csv, basis-of-estimate-revB.md, quote-q-echo-311.txt and budget-actuals-2026-10.csv. Check the Rev B estimate math and rate basis, compare it with Rev A and the quote, track allowances and exclusions, summarize escalation and contingency from the basis of estimate, and give me a cost variance brief against the budget.

## What to look for

- [ ] **E-07** slab on grade is wrong: 420 CY × $185 = **$77,700**, but the estimate carries $82,700.
- [ ] Allowance **AL-02**, $25,000 for rock excavation, is missing from Rev B with no logged reason.
- [ ] **E-12** metal deck is priced at $4.10/SF, but the quote of $395 per square converts to **$3.95/SF**. The quote is also supply-only and expired before Rev B was issued.
- [ ] **E-15** temporary heating at $0 is correct, because the basis of estimate carries it in general conditions.
- [ ] **E-20** storm drainage has no quantity, and the skill doesn't invent one.
- [ ] Escalation of **3.5%** and design contingency of **7%** are reported as stated, with a note that the amounts weren't in the export.
- [ ] Missing inputs, such as quote Q-CON-207, are listed as open questions.

## Result

![Cowork reviewing the Rev B estimate](../../assets/screenshots/estimate-review-result.png)

In this run Cowork found every item above in about two minutes. The Workspace pane credits **Construction Ops**.
