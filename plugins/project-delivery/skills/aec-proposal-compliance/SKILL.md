---
name: aec-proposal-compliance
description: Builds a requirement-by-requirement compliance matrix for an RFP or RFQ response as an Excel-ready table, tracing every "shall", form, page limit, deadline, evaluation criterion and personnel qualification to the solicitation page and the proposal section that answers it. Flags pass/fail items, gaps and contract exceptions, drafts narrative sections to the evaluation criteria, and tailors resumes and project sheets using only facts from the firm's files. For an owner, builds the responsiveness matrix for bids received, per bidder, with clarification questions. Use for "build a compliance matrix", "shred this RFP", "draft our approach section", "tailor these resumes", "pick project sheets", "check the bids for responsiveness". Do NOT use for the bid/no-bid decision or weighted bidder scoring - use aec-rfp-go-no-go; for technical spec review - use aec-spec-section-review; for lessons from past pursuits - use aec-lessons-learned.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: pursuit
---

# Proposal compliance

## Purpose

Make sure nothing the solicitation asks for is missed, that every answer is
where an evaluator expects to find it, and that narratives, resumes and
project sheets speak directly to the evaluation criteria - using only facts
the firm can support.

## Before you start

1. Read `references/firm-profile.md` for perspective, services, market
   sectors, disciplines, contracts, numbering and glossary. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/compliance-matrix-template.md` and
   `references/narrative-and-resume-guide.md`.
3. Decide what the user wants: the **matrix** only, **narrative** drafts,
   **resume and project sheet** tailoring, or all of them. The matrix always
   comes first, because the other outputs are built from it. In owner mode,
   the output is the **bid evaluation matrix** (see below).
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - the solicitation, all addenda, Q&A responses and required forms
   - the draft contract or terms, if included
   - for narratives: the firm's relevant prior proposals, approach notes or
     win themes from the user's Microsoft 365 content
   - for resumes and project sheets: the firm's source resumes and project
     descriptions
   - the proposal outline or draft, if one exists, to fill the response
     location column

## Steps

1. **Establish the document set.** List the solicitation, each addendum and
   each Q&A by number and date. Where an addendum changes a requirement, the
   matrix shows the latest requirement and cites both documents.
2. **Extract requirements.** Read every section, including instructions,
   evaluation criteria, scope, forms, attachments and contract terms. Create
   one row per atomic requirement, using the extraction cues in the template.
   Split compound sentences. Quote short requirements; paraphrase long ones
   and cite the exact page and paragraph.
3. **Classify each row** by type, mandatory or desirable, and the evaluation
   criterion it supports (with the stated points or weight, if given).
   Mark pass/fail items - those that can make a response non-responsive -
   and list them first in the summary.
4. **Map to the response.** If an outline or draft exists, fill the response
   location for each row and set the coverage status. If not, propose an
   outline that follows the solicitation's own order and headings, and map
   rows to it.
5. **Capture format and logistics.** Page limits, font and margin rules,
   file type and naming, number of copies, portal or delivery method,
   signature and notarization needs, and every date. These go in the matrix
   and in a key dates table.
6. **List contract exceptions and questions.** Quote each term the firm may
   want to question or take exception to, cite it by the number in the
   supplied document, and note whether the solicitation allows exceptions.
   Route legal questions to contract counsel; do not argue the clause.
7. **Draft narrative sections** when asked. Follow the solicitation's
   heading for each section, answer the matching requirements in order, and
   echo the evaluation criteria's language. Use only facts found in the
   firm's files; insert `[CONFIRM: ...]` placeholders for anything missing
   (numbers, dates, names, outcomes). Respect page limits using the word
   budget in the guide.
8. **Tailor resumes and project sheets** when asked. Map each key-personnel
   and experience requirement to evidence in the source files, reorder and
   reword to emphasize what the evaluator scores, and list gaps. Never add a
   license, certification, degree, title, project role, date or dollar value
   that is not in the source.
9. **Run the quality bar** and update coverage statuses.

## If the firm profile says you are the owner

The owner is not writing a proposal; it is checking the proposals it
received. Build the **bid evaluation matrix**:

- Rows are the same atomic requirements extracted from the owner's own
  solicitation and addenda.
- For each bidder, add a column set: response location (page in that
  bidder's submission), coverage status, and notes (exceptions,
  qualifications, substitutions, exclusions).
- List per bidder the items that may make the response non-responsive, and
  draft bidder-specific clarification questions. Never reveal one bidder's
  content or pricing in another bidder's questions.
- Flag any exclusion, substitution or qualification that touches a
  quality-critical area, owner document or automatic flag named in the
  profile for the responsible reviewer. The skill does not decide
  responsiveness or award; it prepares the evidence.
- For weighted scoring and a shortlist recommendation, point to
  aec-rfp-go-no-go.

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **Summary** - requirements found, pass/fail items, gaps, exceptions, the
   next deadline.
2. **Compliance matrix** with columns: Req ID, solicitation reference,
   requirement, type, mandatory/desirable, pass/fail (Y/N), evaluation
   criterion and weight, response location, response approach, evidence or
   content source, author, coverage status, notes, source. Owner mode uses
   the bid evaluation layout in the template.
3. **Key dates and submission logistics table** with columns: ID, item,
   date or requirement, source.
4. **Exceptions and questions table** with columns: ID, solicitation or
   contract reference, quoted term, issue, proposed action (question,
   exception, accept), route to, source.
5. **Narrative drafts, tailored resumes and project sheets** if requested,
   using the guide's templates, each followed by a list of `[CONFIRM: ...]`
   items.
6. **Open questions / assumptions**, **Sources reviewed**, and the footer.

When the user asks for a file, produce the matrix as an Excel workbook
(sheets: Matrix, Key dates, Exceptions, Gaps; header row frozen, filters on)
and narratives, resumes and project sheets as Word documents, named with the
profile's `numbering.file_name` pattern.

## Quality bar

Before you answer, check:

- Every requirement row cites the page and paragraph of the solicitation or
  addendum; none is invented or merged with another.
- Every pass/fail item is visible in the summary.
- Coverage statuses use only the template's vocabulary; nothing is called
  "compliant" as a certification.
- Narrative, resume and project-sheet facts all trace to a firm source file,
  or are marked `[CONFIRM: ...]`.
- Page and format limits are respected or the overrun is stated.

A matrix with uncited rows, or a resume with an unsupported credential, is
not ready.

## Example prompts

- "Shred this RFP and its two addenda into a compliance matrix I can paste
  into Excel."
- "Draft Section 3, Project Approach, to the evaluation criteria in Section 5
  of the RFQ, within the four-page limit."
- "Tailor these three resumes and pick the best five project sheets for this
  higher-ed lab pursuit."
- "We got three bids for the warehouse expansion. Build the responsiveness
  matrix and draft clarification questions for each bidder."
