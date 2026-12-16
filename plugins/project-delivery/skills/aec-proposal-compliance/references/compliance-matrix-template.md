# Compliance matrix template

## Requirement extraction cues

Create a row for each sentence or list item that contains, or is governed by,
one of these cues. Read instructions, evaluation criteria, scope of work,
forms, attachments, exhibits, addenda and Q&A.

- Obligation words: "shall", "must", "will", "is required to", "required",
  "mandatory", "at a minimum", "no later than", "is responsible for".
- Submission words: "submit", "include", "provide", "describe", "identify",
  "demonstrate", "list", "attach", "complete", "sign", "acknowledge".
- Desirable words: "should", "may", "preferred", "desirable", "encouraged",
  "optional". These are rows too; mark them Desirable.
- Limits and format: page counts, font, margins, file type, file size, file
  naming, binding, tabs, copies, portal, delivery address, time zone.
- Qualifications: licenses, registrations, years of experience, number of
  similar projects, certifications, key-personnel minimums, bonding capacity,
  insurance limits, financial statements, safety metrics.
- Evaluation: each criterion and sub-criterion with its points or weight, and
  any statement of how it will be scored.
- Forms: every named form, certification, affidavit, acknowledgment of
  addenda, conflict-of-interest or participation-goal form.
- Contract: terms the proposer must accept, acknowledge or take exception to,
  and the stated method for taking exceptions.

Splitting rule: "Provide resumes for the PM and superintendent, limited to
two pages each" becomes four rows (PM resume, superintendent resume, PM page
limit, superintendent page limit) or two rows if the user prefers grouping.
Say which rule you used.

## Requirement types

`Administrative`, `Format`, `Schedule/deadline`, `Qualification`,
`Key personnel`, `Experience`, `Technical approach`, `Management approach`,
`Commercial/pricing`, `Contract/legal`, `Form/certification`.

## Coverage status vocabulary (use only these)

| Status | Meaning |
| --- | --- |
| Not started | No response content yet. |
| Addressed (draft) | Content exists in the draft at the listed location; needs review. |
| Partially addressed | Some elements answered; the gap is described in notes. |
| Gap - no content | The firm has no source content for this; needs a decision. |
| Exception proposed | The firm intends to take an exception or qualify; see Exceptions table. |
| Clarification needed | Requirement is ambiguous; a question to the client is drafted. |
| Not applicable | Requirement does not apply; reason stated in notes. |

Do not use "compliant", "complies" or "meets" as a status. Final review of
responsiveness belongs to the proposal manager.

## Proposer matrix (firm responding)

| Column | Content |
| --- | --- |
| Req ID | `R-001`, `R-002`, ... continuous across batches |
| Solicitation reference | Document, page, section and paragraph as printed |
| Requirement | Short quote, or a paraphrase marked `(paraphrase)` |
| Type | From the requirement types list |
| Mandatory/desirable | `Mandatory` or `Desirable` |
| Pass/fail | `Y` if failure could make the response non-responsive |
| Evaluation criterion and weight | Criterion name and points, or `Not scored` |
| Response location | Proposal volume, section, page or tab |
| Response approach | One line: how the response will answer it |
| Evidence or content source | Firm file that supports the answer |
| Author | Role or name assigned by the user |
| Coverage status | From the vocabulary above |
| Notes | Gaps, assumptions, cross-references to other Req IDs |
| Source | Citation for the row |

Sort by solicitation order. Add a filter-friendly copy sorted by pass/fail
then coverage status if the user wants a working view.

## Bid evaluation matrix (owner checking responses received)

Fixed columns: Req ID, solicitation reference, requirement, type,
mandatory/desirable, pass/fail, evaluation criterion and weight, source.

Then, for each bidder, three columns:

| Column | Content |
| --- | --- |
| [Bidder] - location | Page or tab in that bidder's submission |
| [Bidder] - status | `Addressed`, `Partially addressed`, `Not addressed`, `Exception or qualification`, `Clarification needed` |
| [Bidder] - notes | Exclusions, substitutions, assumptions, quoted where short |

Below the matrix, for each bidder:
- items that may make the response non-responsive (pass/fail rows not
  addressed), with page citations
- exclusions, qualifications and substitutions, with page citations
- clarification questions for that bidder only

Pricing stays in each bidder's own columns. Do not compare prices in
questions sent to bidders.

## Key dates and logistics table

Columns: ID, item, date or requirement, source. Include at least: questions
deadline, pre-proposal meeting (mandatory or optional), addenda cutoff,
submission due date, time and time zone, delivery method, number of copies,
file format, interview window, validity period of the offer, anticipated
award and notice to proceed.

## Exceptions and questions table

Columns: ID, solicitation or contract reference, quoted term, issue, proposed
action (`Question to client`, `Exception in proposal`, `Accept`), route to
(`Contract counsel`, `Proposal manager`, `Leadership`), source.

Cite clause numbers only as they appear in the supplied documents. Summarize
the issue in plain words; do not give a legal opinion.

## Gaps sheet

Columns: ID, Req ID, gap, impact on evaluation (criterion and weight),
options (for example, teaming partner, new hire, alternate experience),
decision owner, due date. This feeds the go/no-go conditions if the pursuit
decision is revisited.

## Excel layout

- One sheet per table: Matrix, Key dates, Exceptions, Gaps.
- Header row frozen, filters on, text wrapped, column widths set for reading.
- Pass/fail rows can be highlighted; also keep the `Y` value so the filter
  works without color.
- A short Notes sheet lists the document set (solicitation, addenda, Q&A
  with dates) and the splitting rule used.
