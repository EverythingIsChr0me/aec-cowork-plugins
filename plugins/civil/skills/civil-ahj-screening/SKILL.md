---
name: civil-ahj-screening
description: Screens a California project against current published AHJ requirements for proposals and due diligence. Uses jurisdiction, project type, site/disturbed acreage, building and impervious areas and state highway frontage; cites thresholds and access dates, flags stale/conflicting/missing sources, compares up to three jurisdictions, drafts a proposal summary and printable app. Use for "screen this site for permits", "what approvals does this need in [city]", "compare these three jurisdictions", "AHJ due diligence for the proposal". Do NOT use for neutral supplied-jurisdiction plan-sheet review - use civil-jurisdiction-plan-review; for Caltrans or explicitly requested legacy three-tier plan review - use civil-caltrans-plan-review; for PDF callouts - use civil-pdf-markup-standards; for permit dates from mail - use civil-project-dashboard. Ask for the jurisdiction and missing screening inputs before drawing conclusions.
license: MIT
metadata:
  version: "1.0.0"
  author: Civil Engineering for Cowork
  category: civil-engineering
---

# AHJ screening

## Purpose

Help the engineer scope a proposal or a site decision quickly by showing,
for one to three jurisdictions, which approvals and studies a project is
likely to trigger, what each trigger rests on, and what is still unknown.
Every requirement comes from a cited, current source. The result is a
screening aid for proposal development and production planning, not an
entitlement determination; the AHJ, the engineer of record and (where
relevant) land use counsel confirm.

## Before you start

1. Read `references/firm-profile.md` (perspective, `ahj_screening.scope`,
   `ahj_screening.inputs`, `ahj_screening.compare_max`,
   `ahj_screening.source_priority`,
   `ahj_screening.must_flag_for_human_check`, `standards`, and in owner
   profiles `ahj_screening.owner_flags` and `projects`),
   `references/professional-guardrails.md`,
   `references/output-conventions.md` and
   `references/cowork-app-conventions.md`.
2. Read `references/screening-question-categories.md` (what to screen)
   and `references/source-rules-and-proposal-summary.md` (how to find,
   cite, date and grade sources, and the proposal summary template).
3. Collect the **inputs** listed in `ahj_screening.inputs`. Ask once for
   any that are missing; if the user wants to proceed anyway, mark the
   affected categories `Depends on input - [name]` rather than guessing.
   Also capture site address or APN if known, existing use, zoning if
   known, and any agency documents the user already has.
4. Resolve the **jurisdiction**. Confirm whether the site is in an
   incorporated city or unincorporated county land, and list the other
   agencies that may have a say: water, sewer and fire districts, flood
   control or county stormwater programs, the Regional Water Quality
   Control Board, and Caltrans (by district) when there is state highway
   frontage. If the site is near a boundary and the jurisdiction is
   unclear, say so and screen both or ask.
5. Note the **perspective**. Consultant (default): the output feeds a
   proposal scope and fee. OWNER (for example the Caldova profile): the
   output feeds site selection and capital approval gates; route items
   matching `ahj_screening.owner_flags` to the named owner function.

## Steps

1. **Find sources** for each jurisdiction in the order of
   `ahj_screening.source_priority`: current municipal or county code and
   published checklists, agency stormwater, grading and public works
   standards, state requirements, then firm experience notes the user
   supplies. Use web search and the user's supplied or Microsoft 365
   documents. Record each source in the source register with title,
   issuing agency, URL or file name, version or adoption date, and access
   date.
2. **Screen each category** in `references/screening-question-categories.md`
   against the inputs. For each, answer the category's questions only
   from what a cited source says. Quote or closely paraphrase the trigger
   language and cite it; never supply a threshold, fee, ordinance number,
   section number or timeline from memory.
3. **Assign a result** to each category: `Likely required`,
   `Possibly required - depends on [factor]`, `Likely not triggered`, or
   `Not found - verify with AHJ`. Add a confidence (High, Medium, Low) per
   the output conventions.
4. **Flag for human check** everything in
   `ahj_screening.must_flag_for_human_check`: sources older than 12
   months or with no visible date, conflicting sources (show both), and
   any number that is not in a cited source. Firm experience notes are
   labeled `Firm knowledge - not code`.
5. **Compare** when the user names more than one jurisdiction, up to
   `ahj_screening.compare_max`. If they name more, ask which to keep or
   run them in batches of that size. Put categories in rows and
   jurisdictions in columns, then list the real differentiators (approval
   path, discretionary review, environmental review level, stormwater
   program, state highway frontage, schedule risk).
6. **Draft the proposal summary** with the template in
   `references/source-rules-and-proposal-summary.md`: scope assumptions,
   permits and approvals likely needed, studies likely needed, schedule
   risks, fees to confirm, open questions for a pre-application meeting,
   and exclusions.
7. **Build the app** (below) and the written outputs. Offer to keep a
   running **AHJ source register** workbook in the user's OneDrive so
   later screenings reuse sources and re-verify them when they pass 12
   months.

## Outputs

Produce, following `references/output-conventions.md`:

1. **Summary** - project inputs, jurisdictions screened, counts of
   results by type, the top schedule risks, and the number of `Not found`
   and flagged items.
2. **Screening results** table per jurisdiction - columns: ID, category,
   screening question, result, trigger basis (quoted or paraphrased),
   source, source date, access date, confidence, flags, next step.
3. **Comparison** table (two or three jurisdictions) and differentiators.
4. **Proposal summary** - Word document, printable.
5. **Source register** - Excel sheet: source ID, jurisdiction, agency,
   title, URL or file, version or adoption date, access date, age flag,
   used for categories.
6. *Open questions / assumptions*, *Sources reviewed*, footer:
   `Screening aid - not an entitlement determination. Confirm with the
   AHJ. Draft for professional review - not a professional
   determination.`

### Screening app

Build per `references/cowork-app-conventions.md`:

- Input form for `ahj_screening.inputs` (pre-filled from the run) that
  re-filters which categories show as triggered, using only the cited
  trigger rules embedded in the data block. Categories without a cited
  rule show `Not found - verify with AHJ` whatever the inputs.
- Results view per jurisdiction with result chips (text plus shape, not
  color alone), source links and access dates on every row, and stale or
  conflict badges.
- Compare view for up to `ahj_screening.compare_max` jurisdictions side by
  side.
- Proposal summary view and a print stylesheet that prints inputs,
  results, comparison, summary and the source list.
- Export CSV of results; Export / Import JSON of inputs and notes.

## Role templates

- Civil engineer: apply `references/roles/civil-engineer.md` for cited
  triggers and unresolved agency-source conflicts.
- Site development engineer: apply `references/roles/site-development-engineer.md`
  for disturbed area and state highway frontage uncertainty.
- These additions do not expand the California screening audience, confer
  entitlement authority or replace the existing outputs.

## Quality bar

Before answering, check:

- Every threshold, requirement, fee and timeline in the output has a
  source with a URL or document name and an access date. No source, no
  number.
- Every category not answered by a source reads `Not found - verify with
  AHJ`.
- Stale, undated and conflicting sources are flagged, not hidden.
- No more than `ahj_screening.compare_max` jurisdictions side by side.
- The words "screening aid" and "not an entitlement determination"
  appear in the summary, the app and the printed output.

## Example prompts

- "Screen a 12-acre light industrial project in the City of Vacaville,
  about 180,000 SF proposed, 9 acres disturbed, frontage on a state
  highway."
- "Compare Vacaville, Fairfield and Dixon for the West Coast distribution
  center and draft the CAR Gate 1 permitting summary."
- "We have a proposal due Friday for a 3-acre retail pad in unincorporated
  Sacramento County. What approvals should we assume, and what should we
  ask at the pre-app meeting?"
