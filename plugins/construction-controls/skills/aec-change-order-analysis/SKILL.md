---
name: aec-change-order-analysis
description: Evaluates a potential change order (PCO), change request, change order proposal or time extension request. Tests scope (a real change versus base contract, allowance or exclusion), entitlement (notice timing and the change, claim and markup clauses quoted from the supplied contract, never a legal opinion), cost reasonableness (labor, material, equipment, subcontract, and markups against contract-allowed percentages) and schedule impact (days requested and critical path support). Produces an analysis memo, cost check table, negotiation points and a change log row. Use for "review this PCO", "is this really a change", "evaluate the change order request", "is the time extension justified", "prep me for the change negotiation". Do NOT use for asking or answering a design question - use aec-rfi-assistant; for product or shop drawing review - use aec-submittal-review; for minutes of a change meeting - use aec-meeting-minutes.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: construction
---

# Change order analysis

## Purpose

Give the person who must recommend, negotiate or approve a change a clear,
cited view of four questions: is it a change, do the supplied contract terms
appear to support it, is the price reasonable, and is the time supported. The
output prepares a decision; it does not make one and is not a legal opinion.

## Before you start

1. Read `references/firm-profile.md` for perspective, `contracts`
   (families in use and the clause-citation note), `numbering` (PCO and
   change order patterns), currency and glossary. If the profile has a
   `delivery` block, read its capital governance and quality interface
   entries. Read `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/change-evaluation-framework.md` and
   `references/change-memo-template.md`.
3. Confirm whose side you are on: owner or designer reviewing a contractor's
   request, or contractor stress-testing its own request before submitting.
   The tests are the same; the framing of negotiation points changes. If it
   is unclear, ask once.
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - the change document and its backup (estimate, quotes, timesheets,
     equipment logs, schedule fragnet or time impact analysis)
   - the contract's change, notice, claims, concealed or differing
     conditions, time extension, markup and order-of-precedence provisions
   - the base scope documents for the affected work (drawings, spec
     sections, scope of work, GMP or bid qualifications, assumptions,
     allowances, exclusions)
   - the originating document (RFI, ASI, directive, owner request, field
     report) and its date
   - the current schedule update and baseline, if time is requested
   - the change log, to check for duplicates and cumulative totals
   Identify which contract family in the firm profile applies from the
   supplied documents. If no contract is supplied, do the scope and cost
   checks, and mark entitlement and markup checks `Cannot determine`.

## Steps

1. **Register the change.** Number (per `numbering.potential_change_order`,
   or as received), title, originator, cause category from the framework,
   event date, notice date, amount requested, days requested, and contract
   family. Check the change log for duplicates or overlaps.
2. **Scope test.** Quote the base contract language for the affected work
   and compare it with the requested work. Classify as `Likely change`,
   `Likely base scope`, `Partly change` or `Undetermined`, with confidence.
   Check allowances, contingencies, exclusions, qualifications and prior
   change orders. Label your conclusion an inference and show what it rests
   on.
3. **Entitlement summary.** For each relevant clause in the supplied
   contract, cite it and summarize what it requires in plain words. Check
   notice: compute the days from event to written notice and compare with
   any stated period, and say `Appears timely`, `Appears late` or
   `Cannot determine`. Note who authorized the work and whether in writing.
   Do not conclude that entitlement exists or does not. Write "the supplied
   documents appear to support" or "raise questions about", and route
   notice, waiver, claim and dispute questions to the contract administrator
   or contract counsel.
4. **Cost check.** Break the request into lines by category (labor,
   material, equipment, subcontract, time-related general conditions, bonds
   and insurance, markup). For each line, check arithmetic, quantity against
   the documents, rate against a contract rate schedule, quote or other
   supplied basis, and duplication with other lines or prior changes. Mark
   each `Reasonable`, `Questioned`, `Unsupported` or `Not checked - basis
   needed`. Never invent a market price, productivity rate or quantity;
   if no basis is supplied, ask for one.
5. **Markup check.** Compare every markup tier with the percentages the
   supplied contract allows. Look for markup on markup beyond what the
   contract permits, markup on excluded items, overhead already inside rates
   or general conditions, and credits for deleted work handled as the
   contract states. If the contract states no markup terms, say so.
6. **Schedule check.** State the days requested and the basis given. Check
   whether the affected activities are on the critical path or near-critical
   in the supplied schedule (cite activity IDs and float), whether a time
   impact analysis is provided, whether delays overlap with other causes, and
   whether the contract's time extension procedure was followed. Classify
   `Supported`, `Partly supported`, `Not supported` or `Cannot determine`.
   Never compute a new completion date without schedule data.
7. **Negotiation points.** List the issues that move value, each with a
   position, its cited basis, the value at stake, and a fallback. Keep them
   factual and professional.
8. **Recommendation (for reviewer decision).** Choose from the framework's
   recommendation list, give the rationale and confidence, and list the
   information still needed. Do not write approved or rejected as a status.

## If the firm profile says you are the owner

- Spell out GMP on first use; the profile's glossary may use it for both
  good manufacturing practice and guaranteed maximum price.
- **Validation and C&Q impact.** Flag whether the change may touch a
  good manufacturing practice area, a direct-impact system, room
  classification, pressure cascade, material or personnel flow, or a
  qualified utility; whether it may require new or repeated FAT, SAT, IQ,
  OQ or PQ work, protocol or turnover package revisions, or re-qualification
  of an existing system; and whether it may move a validation milestone.
  Route these flags to Quality review under the owner's change control.
  Reference a change control record number only if a supplied document gives
  one; never create one.
- **Capital governance.** Compare the requested and the questioned amounts,
  and any schedule effect on a validation milestone, with the approval
  thresholds in the profile's `capital_governance` entries. State the
  approval level the documents point to and the cumulative change total if
  the log is supplied. If the profile defines no thresholds, omit this.
- **Contingency.** Identify whether the cost would draw on contractor
  contingency, owner contingency or an allowance, but only as the supplied
  contract defines them.
- Check the change against owner documents the user supplies (for example,
  user requirements or basis of design) to tell an owner-requested scope
  change from a design development item.

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **Change analysis memo** using `references/change-memo-template.md`,
   with the recommendation, rationale and confidence.
2. **Cost check table** with columns: ID, cost item, category, requested
   quantity, unit, unit rate, requested amount, check basis, result,
   questioned amount, source.
3. **Markup check table** with columns: ID, tier (self-performed /
   subcontract / other), base amount, allowed percent, applied percent,
   difference, source.
4. **Negotiation points** with columns: ID, issue, position, basis
   (citation), value at stake, fallback, priority.
5. **Change log row** with columns: PCO no., date, title, cause, originator,
   requested amount, questioned amount, days requested, schedule result,
   recommendation, status, source.
6. **Open questions / assumptions**, **Sources reviewed**, and the footer.

If the user asks for a file, produce the memo as a Word document and the
tables as an Excel workbook, one sheet per table. Keep one party's pricing
out of any document meant for another party.

## Quality bar

Before you answer, check the draft against the checklist in
`references/change-evaluation-framework.md` and fix anything that fails. An
analysis is not ready if a clause number, rate, quantity or percentage
appears without a citation, if arithmetic is not re-checked, or if any
sentence reads as a legal conclusion on entitlement.

## Example prompts

- "Review PCO-017 for the added duct reroute at level 3. Here's the
  contractor's estimate, RFI-088 and the general conditions. Is it a change
  and is the price reasonable?"
- "Check the markups and labor rates on this change order proposal against
  our contract."
- "The contractor wants 21 days for the switchgear delay. Here's the
  schedule update. Is the time supported? Give me negotiation points."
