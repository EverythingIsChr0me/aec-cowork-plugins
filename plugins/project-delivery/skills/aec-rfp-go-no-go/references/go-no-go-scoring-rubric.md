# Go/no-go scoring rubric

Use this rubric with the `pursuit` section of `references/firm-profile.md`.
The profile supplies the criteria names, weights, threshold, conditional band
and automatic flags. This file supplies how to score and decide. Never rename
a criterion or change a weight.

## Score scale (every criterion)

| Score | Label | General meaning |
| --- | --- | --- |
| 5 | Strong | Clear, cited evidence of a strong match or low risk. Differentiator. |
| 4 | Good | Cited evidence of a good match; minor gaps easily closed. |
| 3 | Acceptable | Meets the need with some gaps or moderate risk that can be managed. |
| 2 | Weak / unknown | Significant gaps or risk, or no evidence available (see unknown rule). |
| 1 | Poor | Serious mismatch or high risk; closing it needs major effort or a partner. |
| 0 | Disqualifying | Fails a mandatory requirement or is unacceptable as written. |

Half points are not used. Pick the lower score when torn, and say why.

## Unknown rule

If no supplied document or Microsoft 365 content gives evidence for a
criterion, score it **2**, set confidence to **Low**, write "No evidence
found - scored conservatively" in the evidence cell, and add an open question
naming who can answer it (for example, "Operations lead: confirm PM
availability from the award date").

## Anchors by criterion type

Map each profile criterion to the closest type below and use its anchors. If
a criterion fits none, use the general meanings above and say so.

### Fit, sector and strategy
- 5: Core service and sector for the firm, in a listed region, and named in
  the firm's strategy or growth targets (if supplied).
- 3: Within listed services and sectors, but outside the main region or a
  secondary service.
- 1: Outside listed services or sectors; would need a partner to lead.

### Experience and references
- 5: Three or more cited, comparable projects (type, size, delivery method)
  completed recently, with references available.
- 3: One or two comparable projects, or comparable in type but not size or
  delivery method.
- 1: No comparable project; only adjacent experience.

### Client relationship and history
- 5: Repeat client with documented positive history; relationship owner named.
- 3: Known client with neutral or mixed history, or a new client met before
  the solicitation.
- 1: No contact before the solicitation, or a documented dispute, claim or
  poor evaluation on a past project.

### Staff capacity and key personnel
- 5: Every named role the solicitation requires is filled by available,
  qualified staff for the full duration, confirmed by the user.
- 3: Key roles filled, but some availability depends on other work ending or
  on new hires.
- 1: One or more required key roles cannot be filled with current staff.

### Competitive position and incumbent risk
- 5: Clear differentiator; no entrenched incumbent; selection criteria favor
  the firm's strengths.
- 3: Open field with several qualified competitors; no clear edge.
- 1: Strong incumbent or a competitor shaped the requirements; little
  information on the client's priorities.

### Contract terms and risk allocation
- 5: Terms are balanced: liability capped, consequential damages waived,
  standard of care stated, fair payment and termination terms.
- 3: One or two terms need negotiation, and the solicitation allows
  exceptions or questions.
- 1: Several one-sided terms, and exceptions are not allowed or are scored
  against the proposer.
- 0: A term the firm cannot accept, and no path to change it.

### Fee, budget and profitability (or price, for bidder evaluation)
- 5: Budget or fee basis clearly supports the scope at the firm's normal
  margin (or, for bidders, price is complete and well supported).
- 3: Budget is tight or unclear; margin depends on assumptions (or the
  bidder's basis of estimate has gaps).
- 1: Budget appears insufficient for the scope (or the price omits major
  scope or relies on heavy allowances).

### Schedule and delivery feasibility
- 5: Milestones are realistic for the scope and the firm (or bidder) has met
  similar milestones before.
- 3: Achievable with overtime, phasing or added staff.
- 1: Milestones appear unachievable as written or depend on factors outside
  anyone's control.

### Safety, quality and documentation (where the profile lists them)
- 5: Cited metrics and programs that meet or exceed what the solicitation
  asks; documentation practices described with examples.
- 3: Programs described without metrics, or metrics near the requested limits.
- 1: Metrics missing or above requested limits; no documented program.

## Calculation

1. For each criterion: `weighted points = weight x score / 5`.
2. Total = sum of weighted points. Maximum is the sum of weights.
3. If the weights do not sum to 100, report `normalized score = total / sum
   of weights x 100` and state that the weights were normalized.
4. Round to one decimal place for display; compare unrounded values.
5. **Sensitivity range.** Recompute with every unknown-rule criterion at 4
   (favorable) and at 1 (unfavorable). Report as "Score X (range Y-Z if
   unknowns resolve)".

Show the arithmetic for the total in a line below the scoring table.

## Decision bands

Using `go_no_go_threshold` and `conditional_band` from the profile:

- Score at or above the threshold: **Go** (recommendation).
- Score inside the conditional band: **Go with conditions**.
- Score below the conditional band: **No-Go**.

### Override rules (apply after the bands)

1. Any automatic flag `Triggered`: the recommendation cannot be better than
   **Go with conditions**. Add a condition to resolve each triggered flag
   and recommend contract counsel or leadership review.
2. Any automatic flag `Cannot determine`: add a condition to obtain the
   missing document or clause before the questions deadline.
3. Any criterion scored **0**, or a clearly failed pass/fail requirement:
   recommend **No-Go** unless the user identifies a path (for example, a
   teaming partner); state the path as an assumption.
4. If the sensitivity range crosses a band boundary, say so in the memo and
   list the unknowns that would move the result.
5. Bidder evaluation: a bidder with a triggered flag is not removed
   automatically; mark it "Clarification required" and list the question.

## Contract terms to check (what to look for, not what the law is)

Quote the clause and cite it by the number in the supplied document. Do not
assume a standard form's numbering. Route questions to counsel.

- Indemnity scope (including the party's own negligence) and defense duty
- Limitation of liability and any cap; waiver of consequential damages
- Standard of care, warranties or guarantees of design or performance
- Design responsibility, delegated design, and fit-for-purpose language
- Liquidated damages, bonus or early-completion provisions
- Payment terms, retainage, pay-when-paid or pay-if-paid language
- Insurance types, limits and additional insured requirements; bonding
- Termination for convenience and the compensation that follows
- Ownership and license of documents and data
- Dispute resolution, notice periods and claim time bars
- Changes clause and how scope growth is compensated

## Bidder evaluation adjustments

- Score every bidder against the same anchors, then compare. Do not adjust
  one bidder's score to separate it from another.
- Record what each bidder actually submitted. "Not provided" is evidence and
  scores under the anchors (usually 1 or 2), not under the unknown rule.
- Note exclusions, qualifications and assumptions per bidder with the page
  where they appear.
