# Design Production for Cowork

For civil and building designers, CAD technicians, architectural drafters and BIM staff. It drafts the checking and coordination work that happens before a drawing set goes out.

## Skills

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Design QA/QC (`aec-design-qaqc-review`) | Merge reviewer comments into one de-duplicated comment-response log, or generate a QA/QC checklist for a design stage. | *Merge the owner's and our QA lead's DD comments into one log.* |
| Spec section review (`aec-spec-section-review`) | Find conflicts, stale references and vague language in a specification section. | *Review Section 08 71 00 for conflicts and stale references.* |
| BIM issue triage (`production-bim-issue-triage`) | Merge clash exports into one deduplicated issue register and draft a coordination agenda. | *Merge these two clash exports and prepare the coordination agenda.* |
| Information delivery check (`production-information-delivery-check`) | Compare a model and drawing delivery against the EIR or BEP: naming, revisions and asset fields. | *Check Exchange 3 against our EIR.* |

Full prompts are in the [prompt library](../prompts.md#design-production).

## See it work

The [BIM clash triage example](../../examples/bim-clash-triage/README.md) has two overlapping clash exports with duplicates and status conflicts.

![Cowork merging two clash exports](../../assets/screenshots/bim-triage-result.png)

## What it won't do

- Edit models or drawings. It works from exported reports and registers.
- Certify a model or claim formal ISO 19650 compliance.
- Merge clashes it can't match on evidence. Possible duplicates stay separate and are flagged.

## Sample files

[`tests/fixtures`](../../tests/fixtures) has a synthetic input set for each skill, under the skill's name.
