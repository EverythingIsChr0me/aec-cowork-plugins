# Comment-response log template

## Common fields (normalize every comment into these)

| Field | Content |
| --- | --- |
| Source file | Name of the file or email the comment came from |
| Reviewer | Name or role, and organization |
| Original ID | Reviewer's own number, markup number or a generated `[file]-[n]` if none |
| Date | Date of the review |
| Discipline | Profile discipline code, or `G` for general / cross-discipline |
| Sheet or section | Drawing sheet number or specification section as printed |
| Location | Detail, grid, room, paragraph or page |
| Comment | Verbatim text (trim greetings and signatures only) |
| Reviewer priority | As the reviewer gave it, else blank |

If a comment covers two disciplines or two unrelated issues, split it into
two rows and note the split in both rows.

## Comment ID pattern

`{discipline code}-{###}`, for example `A-001`, `M-014`, `G-003`. Number
within each discipline in sheet order. If the firm profile's `numbering`
section defines a comment pattern, use that instead. Keep IDs continuous
across batches.

## De-duplication rules

Two or more comments are **duplicates** and merge into one row only when all
of these are true:

1. Same discipline.
2. Same sheet or section, and the same or overlapping location (or one
   comment is general and the other is a specific instance of it).
3. Same issue and the **same requested outcome** (for example, both ask to
   add a dimension, both ask to coordinate a duct with a beam).

When merging:
- keep the clearest wording as the consolidated comment, and append any
  extra detail from the others in brackets
- list every reviewer and original ID in the reviewers column
- take the highest severity among the merged comments
- note "Merged: n comments" in the notes

**Related but not duplicate** - same location, different issue, or the same
issue at different locations: keep separate rows and cross-reference IDs.

**Conflict** - same issue and location, but incompatible requested outcomes
(for example, one reviewer asks to delete a door, another asks to widen it):
keep separate rows, mark both `Conflict - decision needed`, add a Conflicts
table entry, and name the decision owner (project manager, owner
representative, or discipline lead, as the user specifies).

**Repeat comments** - the same comment applied to many sheets (for example,
"title block date wrong" on 40 sheets): one row, with the sheet list in the
location column.

Reconcile counts in the summary: total original comments = rows not merged
+ comments merged into rows + comments split (counted once per original).

## Categories

| Category | Use for |
| --- | --- |
| Coordination | Conflicts between disciplines, drawings and specs, or systems |
| Code or regulatory question | A reviewer questions code, accessibility, fire, energy or regulatory compliance; route to the responsible professional |
| Owner requirement | Program, standards, owner documents or operational needs |
| Constructability | Buildability, sequencing, access, tolerances |
| Completeness | Missing information, details, schedules, sections or calculations |
| Technical | Design content within one discipline (sizing, selection, performance) |
| Specification | Spec content, references, products |
| Cost or schedule | Budget, value engineering, long-lead items, phasing |
| Drafting or editorial | Annotation, title blocks, references, spelling, formatting |
| Quality-critical | Items the firm profile's quality interfaces name; flag for the quality reviewer |

## Response codes

| Code | Meaning |
| --- | --- |
| Will incorporate | Design team agrees and will revise in the next issue. |
| Incorporated | Revision made; cite sheet or section and revision. Only if the source shows it. |
| Clarification | No change; the response explains where the information is. |
| Disagree | No change; the response gives the reason. Reviewer to accept or escalate. |
| Decision needed | Requires a decision by the owner, PM or responsible professional. |
| Deferred | Will be addressed at a later stage; name the stage. |
| Not applicable | Comment does not apply; give the reason. |

Proposed responses are drafts for the design team. Where the response needs
an engineering judgment or a code interpretation, write: "[Discipline lead /
engineer of record] to confirm: [specific question]".

Status uses the shared vocabulary only: `Open`, `In progress`,
`Answered - pending review`, `Closed`, `Void`. Default is `Open`.

## Log layout

```
| Comment ID | Discipline | Sheet or section | Location | Comment (consolidated) |
| Reviewers and original IDs | Reviewer priority | Severity | Category |
| Proposed response (draft) | Response code | Responsible | Due | Status | Source |
```

In owner mode, rename "Proposed response (draft)" to "Requested action from
designer", add "Designer response" and "Owner back-check" columns, and add an
"Internal only" Y/N column so internal comments can be filtered out before
transmittal.

## Conflicts table

Columns: ID, linked comment IDs, competing requests (one line each, with
reviewer), decision owner, decision (blank), source.

## Summary block

```
Sources: [n] files from [n] reviewers, [n] original comments
Log: [n] rows ([n] merged from [n] duplicates; [n] split)
By severity: Critical [n], Major [n], Minor [n], Observation [n]
By discipline: [code n, code n, ...]
Conflicts needing decision: [n]
Recurring themes: [theme - n comments - IDs]
```

## Excel layout

Sheets: Comment log, Conflicts, Checklist (if produced), Sources. Header row
frozen, filters on, text wrapped. A Sources sheet lists each file with
reviewer, date and original comment count so the reconciliation can be
checked.
