# Project Delivery for Cowork

For project managers, project engineers, program managers, design managers and construction managers. It drafts the documents that move a project from pursuit to closeout.

## Skills

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Go/no-go (`aec-rfp-go-no-go`) | Score an RFP or RFQ against your firm's pursuit criteria and draft a decision memo. Owners can use it to level bidder responses. | *Here's the RFQ and addendum with my notes. Go or no-go?* |
| Proposal compliance (`aec-proposal-compliance`) | Turn an RFP into a requirement-by-requirement compliance matrix you can paste into Excel. | *Shred this RFQ and addendum into a compliance matrix.* |
| RFI assistant (`aec-rfi-assistant`) | Draft an outgoing RFI from a field issue, or triage and draft a response to an incoming one. | *Draft an RFI for the door 114B problem and give me the log row.* |
| Meeting minutes (`aec-meeting-minutes`) | Turn a transcript or rough notes into formal minutes that carry open items forward by number. | *Write the OAC meeting 15 minutes and carry the open items forward.* |
| Lessons learned (`aec-lessons-learned`) | Write a blameless after-action review with root causes and owned recommendations. | *Write the lessons learned for the construction phase.* |
| Risk and decision register (`delivery-risk-decision-register`) | Build or update a linked register of risks, assumptions, issues and decisions, and say what needs escalating. | *Update our register to the 6 November status date and tell me what needs escalating.* |

Full prompts are in the [prompt library](../prompts.md#project-delivery).

## See it work

The [meeting minutes example](../../examples/meeting-minutes/README.md) includes a synthetic Teams transcript, the prompt and the findings a good draft should contain.

![Cowork drafting OAC meeting minutes](../../assets/screenshots/meeting-minutes-result.png)

## What it won't do

- Decide whether to pursue work. The memo recommends; your leadership decides.
- Attribute a statement to someone the transcript doesn't identify. Unknown speakers are flagged.
- Treat a suggestion as a decision. Only items the meeting actually decided are recorded as decisions.
- Send RFIs, minutes or transmittals. It drafts; you send.

## Sample files

- [`tests/fixtures`](../../tests/fixtures) has a synthetic input set for each skill, under the skill's name.
- [`samples/legacy/aec`](../../samples/legacy/aec) has shorter inputs from the earlier AEC package.
