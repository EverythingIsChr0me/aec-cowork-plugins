---
name: aec-design-qaqc-review
description: Runs design-stage QA/QC in two modes. CONSOLIDATE - merges comments from several reviewers (Excel logs, PDF markups, Word comments, emails) into one de-duplicated comment-response log by discipline, keeping reviewer IDs, flagging conflicts, rating severity and drafting responses. CHECKLIST - generates a discipline QA/QC checklist for a design stage, tailored to the project, profile disciplines and recurring comment themes. For an owner, consolidates stakeholder comments on the designer's submission and checks it against owner requirements. Use for "consolidate these review comments", "merge the markups into one log", "comment-response matrix", "QA/QC checklist for DD". Do NOT use for spec section review - use aec-spec-section-review; for contractor submittals - use aec-submittal-review; for questions to the designer - use aec-rfi-assistant; for meeting notes - use aec-meeting-minutes; for project lessons - use aec-lessons-learned.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: design
---

# Design QA/QC review

## Purpose

Turn a pile of overlapping review comments into one clean log that the design
team can answer once, and give each discipline a stage-appropriate checklist
so fewer comments are needed next time.

## Before you start

1. Read `references/firm-profile.md`, especially `firm.perspective`,
   `disciplines`, `numbering`, `specifications`, `glossary`, and
   `delivery` (owner documents, quality interfaces, capital governance) if
   present. Read `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/comment-log-template.md` and
   `references/discipline-qaqc-checklists.md`.
3. Decide the mode:
   - **Consolidate** - the user supplies comments from two or more
     reviewers, or one long set to clean up.
   - **Checklist** - the user wants a QA/QC checklist for a design stage.
   - **Both** - consolidate first, then add checklist items for recurring
     themes.
   If it is unclear, ask once: "Do you want the comments consolidated, a
   checklist, or both?"
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - project name or number and the design stage (as the contract or firm
     names it)
   - the comment sources, with reviewer name or role and date for each
   - the drawing index and specification table of contents, to validate
     sheet and section references
   - for checklists: project type, sector, disciplines in scope, and any
     firm or owner standards, prior lessons learned or prior comment logs

## Consolidate mode

1. **Inventory the sources.** List each comment source with reviewer,
   organization, date and comment count. Keep each reviewer's original
   comment IDs.
2. **Normalize** each comment into the template's common fields: discipline,
   sheet or section, location, comment text (verbatim; trim greetings only),
   reviewer, original ID and reviewer-assigned priority if any. Assign the
   discipline with the profile's codes; use `G` (general) for cross-cutting
   comments and say so.
3. **De-duplicate** using the template's matching rules. Merge true
   duplicates into one row, keep every reviewer and original ID, and keep
   the clearest wording plus any extra detail from the others. Never merge
   comments that ask for different outcomes.
4. **Flag conflicts.** Where reviewers ask for opposite or incompatible
   changes, keep them as linked rows marked `Conflict - decision needed`
   with the decision owner. Do not choose.
5. **Categorize and rate.** Assign a category from the template and a
   severity from the shared scale, with a one-line reason for Critical and
   Major. Keep the reviewer's priority in its own column if they gave one.
6. **Draft proposed responses** for the design team, using the template's
   response codes. Base them on the documents; if a response needs an
   engineering judgment, a code interpretation or a design decision, write
   the question the responsible professional must answer instead. Leave
   `Status` as `Open` unless a source shows otherwise.
7. **Number** comments with the template's ID pattern, grouped by
   discipline, continuous across batches.
8. **Summarize** counts by discipline, severity and category, how many
   duplicates were merged, how many conflicts need decisions, and the
   recurring themes (three or more similar comments).

## Checklist mode

1. **Confirm the stage** and its intent from the contract or firm documents
   if supplied; otherwise use the stage descriptions in the checklist
   reference and label that as an assumption.
2. **Select disciplines** from the profile's `disciplines` list that are in
   scope, plus the general and cross-discipline coordination list.
3. **Pull the stage items** for each discipline from the checklist
   reference, then tailor: remove items that do not apply to the project
   type, add items from supplied firm or owner standards (cited), and add
   items from recurring comment themes or lessons learned (cited to the
   log or report).
4. **State the basis** of each item: `Contract`, `Owner requirement`,
   `Firm standard`, `Prior comment theme` (all cited) or `General practice`
   (not a project requirement).
5. Items that require a code or regulatory check are written as "Confirm
   with [responsible professional] that ..." - the checklist prompts the
   check; it never records compliance.

## If the firm profile says you are the owner

The owner reviews the designer's stage submission and sends one voice back.

- Consolidate comments from the owner's stakeholders (for example,
  operations, maintenance, safety, quality, commissioning, project controls)
  into one log addressed to the designer of record. Mark comments that are
  internal-only so they are removed before transmittal.
- The proposed response column becomes **Requested action from designer**;
  the designer answers in the response column.
- Build the checklist around the owner's acceptance of the stage: traceability
  to the owner documents the profile lists, gate deliverables in the
  profile's capital governance, and owner-side scope (for example, testing,
  turnover and commissioning requirements).
- Flag comments that touch quality-critical areas, systems or utilities named
  in the profile's quality interfaces for the responsible quality reviewer.
  Flag only; never decide regulatory or quality impact.

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **Summary** with counts, conflicts and recurring themes.
2. **Comment-response log** (consolidate mode) with columns: Comment ID,
   discipline, sheet or section, location, comment (consolidated), reviewers
   and original IDs, reviewer priority, severity, category, proposed
   response (draft), response code, responsible, due, status, source.
3. **Conflicts table** with columns: ID, linked comment IDs, the competing
   requests, decision owner, source.
4. **Discipline QA/QC checklist** (checklist mode) with columns: ID,
   discipline, stage, check item, basis, reviewer, result (`Yes`, `No`,
   `N/A`, `Not reviewed`), comment ID if raised, source.
5. **Open questions / assumptions**, **Sources reviewed** (including the
   limits of the review), and the footer.

If the user asks for files, produce an Excel workbook (sheets: Comment log,
Conflicts, Checklist, Sources; header row frozen, filters on), named with the
profile's `numbering.file_name` pattern.

## Quality bar

Before you answer, check:

- Every original comment appears in exactly one log row, either alone or as
  part of a merged row; the merged count reconciles to the source counts.
- No comments with different outcomes were merged; conflicts are visible.
- Every row cites its source file and the reviewer's original ID.
- Sheet and section references match the index or TOC, or the mismatch is
  noted.
- Proposed responses do not assert code compliance or make engineering
  judgments; nothing is marked `Closed` without evidence.
- Checklist items state their basis, and general practice is not presented
  as a project requirement.

A log that loses a reviewer's comment, or a checklist item that "certifies"
anything, is not ready.

## Example prompts

- "Here are the DD comments from the owner, the structural peer reviewer and
  our internal QA lead. Merge them into one comment-response log by
  discipline."
- "Make a CD-stage QA/QC checklist for a two-story medical office building,
  architectural, structural and MEP."
- "Consolidate our stakeholders' comments on the designer's 60% package and
  add checklist items for the themes that keep coming up."

## Role templates

- Civil designer (signals: "plan and profile", "stationing", "alignment", "civil sheets",
  "storm or utility sheets"): `references/roles/civil-designer.md`.
- CAD technician (signals: "title block", "sheet index", "layers", "revision clouds",
  "drafting QA before issue"): `references/roles/cad-technician.md`.
- Architectural drafter (signals: "door tags", "room tags", "finish tags", "keynotes",
  "tag consistency across sheets"): `references/roles/architectural-drafter.md`.
