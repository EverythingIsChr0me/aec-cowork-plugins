---
name: controls-document-register
description: Builds a construction-stage document register from supplied document lists, transmittal exports, revision and status conventions and delivery requirements. Produces a current, superseded and missing-document register and a draft transmittal checklist; supersession requires transmittal or other supplied evidence. Use for "build the current drawing register from this document list and transmittal log", "which revisions are current or superseded", "what required documents are missing", "draft the transmittal checklist". Do NOT use for BIM model attribute or COBie delivery QA - use production-information-delivery-check. Do NOT use for specification clause conflicts - use aec-spec-section-review. Do NOT use for reviewing contractor submittal content - use aec-submittal-review. Do NOT use to delete documents, change permissions or distribute transmittals - outside scope. If the user only says "check the documents" without saying register, transmittal or content review, ask which one before starting.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: construction-controls
---

# Document register

## Purpose

Give the document controller a traceable register showing which revision of each document is current,
which revisions are superseded with evidence, which required documents are missing, and what must be
checked before the next transmittal. The output is a draft. It never deletes records, changes access
or sends anything.

## Before you start

1. Read `references/firm-profile.md`, `references/professional-guardrails.md`,
   `references/output-conventions.md` and `references/data-boundaries.md` and follow them.
2. Read `references/register-rules.md` for status definitions, evidence rules and table layouts.
3. If the request matches a role template (see Role templates), read it too.
4. Use the project's revision and status convention only as supplied. If none is supplied, do not
   judge revision formats; list the gap.

## Inputs

| Input | Required? | If missing |
| --- | --- | --- |
| Document list or register export (number, title, revision, date, status) | Required | Stop; ask for it. |
| Transmittal log or export (number, date, document, revision, purpose, recipient role) | Critical for supersession | List revisions as recorded. Mark no revision Superseded or Current-issued. Write "Incomplete - critical input missing: transmittal evidence". |
| Revision and status convention | Optional | Skip format checks; record the gap. |
| Delivery requirements or required-document list | Optional | Skip the missing-document check; say "Not assessed". |

## Workflow

1. **Identify the set.** Record project, files, row counts, register date and convention source.
2. **Normalize identifiers.** Keep document numbers exactly as supplied. Do not merge numbers that
   differ by punctuation without saying so as an assumption.
3. **Group revisions per document number.** Find the highest revision recorded in the list.
4. **Match transmittals** by document number and revision. A transmittal row with a blank revision
   is not matched to any revision; report it and ask.
5. **Assign register status** per `references/register-rules.md`:
   - `Current - issued`: the latest revision with transmittal evidence.
   - `Superseded`: an older revision, only when a later revision of the same document has
     transmittal evidence or a supplied record says it supersedes it. Cite that evidence.
   - `Issue not evidenced`: a revision recorded in the list with no transmittal. The earlier issued
     revision stays `Current - issued` until evidence is supplied.
   - `Missing`: a required document not in the list.
   - `Conflict`: the same number with different titles, disciplines or dates for one revision.
6. **Check conventions** where supplied: revision format, status-to-revision rules (for example a
   construction status on a preliminary revision), required metadata.
7. **Check delivery requirements**: each required document present, at the required status.
8. **Draft the transmittal checklist** for the next issue: documents, revisions, evidence of current
   status, purpose, recipient role, open blockers. Label it draft; do not mark it sent.
9. **Assemble the output** and run the quality checks.

## Output

Follow `references/output-conventions.md`. In this order:

1. **Title and summary** - project, register date, counts by status, decision needed.
2. **Document register** - columns: ID, Doc No, Title, Rev, Rev date, Register status, Evidence
   (transmittal no. or "None"), Superseded by, Source.
3. **Exceptions** - columns: ID, Doc No, Rev, Exception (Issue not evidenced / Missing / Conflict /
   Convention / Blank revision), Observed values, Severity, Source, Question for owner.
4. **Missing documents** - columns: ID, Required Doc No, Title, Requirement source, Found in list
   (No), Action.
5. **Draft transmittal checklist** - columns: Item, Doc No, Rev, Evidence of current status, Purpose,
   Recipient role, Blocker.
6. **Input coverage** ledger per `references/data-boundaries.md`.
7. **Open questions / assumptions**, **Sources reviewed**, then the footer
   `Draft for professional review - not a professional determination.`

If the user asks for a file, produce an Excel workbook with one sheet per table.

## Boundaries

- Supersession requires evidence. Never mark a revision superseded because a higher revision exists
  in a list.
- Never delete, archive, rename or hide records, change permissions or folder access, or send,
  distribute or upload a transmittal. Say that the user must do it and that nothing was sent.
- Do not infer a blank revision, recipient or date from neighboring rows.
- BIM model attribute, COBie or information-requirement delivery QA - hand off to
  `production-information-delivery-check`.
- Specification clause conflicts - hand off to `aec-spec-section-review`.
- Content review of a contractor submittal - hand off to `aec-submittal-review`.

## Role templates

- Document controller (signals: "document controller", "drawing register", "transmittal log",
  "revision convention", "issue sheet"): `references/roles/document-controller.md`.

## Quality checks

- Every `Superseded` row cites the transmittal or record that evidences the newer issue.
- Every revision without a transmittal is `Issue not evidenced`, and the prior issued revision is
  still `Current - issued`.
- Duplicate numbers with different titles appear as `Conflict`, not merged.
- Blank revisions stay blank and are listed as exceptions.
- No claim that anything was sent, deleted or changed.
- The input-coverage ledger, open questions, sources reviewed and footer are present.
