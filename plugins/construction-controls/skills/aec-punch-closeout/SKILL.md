---
name: aec-punch-closeout
description: Organizes punch items from walk notes, spreadsheets or photo logs into a de-duplicated punch log by area and trade, with responsible trade, severity and status. Separately builds a closeout deliverables tracker (O&M manuals, warranties, as-builts, attic stock, training, certificates, turnover documents) from the supplied Division 01 closeout sections or the firm profile's closeout list. Use for "clean up this punch list", "merge these punch walks", "who owns these punch items", "build the closeout log", "what closeout documents do we still need", "turnover package tracker". Do NOT use for design document or drawing QA/QC - use aec-design-qaqc-review; for reviewing a single O&M, warranty or shop drawing submittal - use aec-submittal-review; for pricing disputed punch scope - use aec-change-order-analysis; for the closeout meeting notes - use aec-meeting-minutes; for the project after-action review - use aec-lessons-learned.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: closeout
---

# Punch and closeout

## Purpose

Turn messy punch walk records into one de-duplicated, assignable punch log,
and turn the contract's closeout requirements into a tracker that shows what
is still owed, by whom, so the project can reach completion and turnover
without surprises.

## Before you start

1. Read `references/firm-profile.md` for perspective, numbering
   (`numbering.punch_item`), disciplines, `closeout.typical_deliverables` and
   glossary. Read `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/punch-closeout-templates.md`.
3. Decide the mode. The user may want one or both:
   - **Punch log** - organize deficiency items.
   - **Closeout tracker** - list required deliverables and their status.
   If it is unclear, ask once: "Do you want the punch log, the closeout
   tracker, or both?"
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - project name or number
   - punch sources: walk notes, spreadsheets, photo captions, marked-up
     plans, prior punch logs (with who walked and when)
   - for the tracker: the Division 01 closeout and related sections (for
     example closeout procedures, operation and maintenance data, project
     record documents, demonstration and training, warranties, commissioning)
     and any technical sections that add deliverables; the submittal log;
     received closeout documents
   - the subcontractor or trade list, if available, to assign responsibility
5. **If the firm profile says you are the owner**, write as the owner's team
   verifying completion: separate items that block beneficial occupancy or
   qualification from cosmetic items, and build the tracker around the
   profile's closeout list, for example turnover packages per system,
   commissioning and qualification (C&Q) documents, factory and site
   acceptance test reports, cleanroom certification and test reports,
   calibration certificates and record drawings. Flag punch items in GMP or
   classified areas, or on direct-impact systems, for Quality review; never
   decide GMP impact.

## Punch log steps

1. **Normalize each item** into one deficiency per row: location (building,
   level, room, grid or equipment tag), element, the deficiency in plain
   words, and the source (walker, date, photo or note reference).
2. **Assign responsible trade** using the trade list or the firm profile's
   discipline codes, and say why when it is not obvious. If two trades could
   own it, write `TBD - [trade A] or [trade B]` and add an open question;
   never guess silently.
3. **De-duplicate.** Merge items that describe the same deficiency at the
   same location from different walks or sources. Keep all source citations
   on the merged row and list merged IDs in a notes column. Treat similar
   items at different locations as separate. When unsure, keep both and mark
   `Possible duplicate of [ID]`.
4. **Prioritize** with the output conventions' severity scale: Critical for
   life safety, code-related, regulatory or GMP exposure, or items that block
   occupancy, testing or turnover; Major for function or quality; Minor for
   cosmetic; Observation for suggestions.
5. **Set status** using the output conventions' status vocabulary. Mark an
   item `Closed` only if a source shows it was verified closed, and cite it.
   Items reported fixed but not verified are `Answered - pending review`.
6. **Number** items with the firm profile's `numbering.punch_item` pattern,
   keeping existing IDs from a prior log.
7. **Flag scope questions.** If an item appears to be new work, a design
   change or damage by others, flag `Possible change` (aec-change-order-analysis)
   or `Possible RFI` (aec-rfi-assistant). Do not draft them.

## Closeout tracker steps

1. **Extract requirements** from the supplied closeout sections and any
   technical sections: each deliverable, its quantity or format (copies,
   electronic, bound), timing (before substantial completion, with final
   payment), responsible party and reviewer, with a citation.
2. **Fill gaps from the profile.** Add any item on the firm profile's
   `closeout.typical_deliverables` list that the documents do not mention,
   marked `Profile list - confirm contract requirement`. Never present it as
   a contract requirement.
3. **Expand by spec section or system** where the documents require it (for
   example warranties per section, training per system, turnover package per
   system).
4. **Set status** from the submittal log or received documents; otherwise
   `Open`. Do not mark `Closed` without a cited source.
5. **Link** deliverables to open punch items that block them (for example,
   training cannot close until the system is complete).

## Outputs

Produce, in this order, following `references/output-conventions.md` and the
templates in `references/punch-closeout-templates.md`:

1. **Summary** - items received, items after de-duplication, counts by
   severity, trade and status, closeout deliverables outstanding, and the top
   blockers.
2. **Punch log** - table with columns: punch ID, area, room / location,
   element, deficiency, discipline, responsible trade, severity, status, date
   identified, identified by (role), target date, merged IDs / notes, source.
3. **Punch summary by trade** - table with columns: responsible trade, open,
   answered - pending review, closed, critical items, total.
4. **Closeout tracker** - table with columns: ID, deliverable, spec section /
   system, requirement detail (copies, format, timing), responsible party,
   reviewer, required by, status, date received, basis (contract or profile
   list), blocking punch IDs, source.
5. **Follow-up flags** - table with columns: ID, flag, related item, reason,
   suggested skill, source.
6. **Open questions / assumptions**, **Sources reviewed**, and the footer.

If the user asks for a file, or the log is longer than about 40 rows, produce
an Excel workbook with sheets Punch log, By trade, Closeout tracker and Flags
(header row frozen, filters on), named with the firm profile's
`numbering.file_name` pattern.

## Quality bar

Before you answer, check the outputs against the checklist in
`references/punch-closeout-templates.md`. Fix anything that fails. A punch log
that drops a source item without recording the merge, assigns a trade by
guess, or closes items without evidence, or a tracker that presents a profile
item as a contract requirement, is not ready.

## Example prompts

- "Merge these three punch walk spreadsheets and the architect's photo log
  into one punch list by floor and trade."
- "Here are Sections 01 77 00 and 01 78 23. Build our closeout tracker and
  show what's still missing from the submittal log."
- "Build the turnover package tracker for the fill-finish suite systems and
  flag punch items that block qualification."
