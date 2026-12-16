---
name: civil-caltrans-plan-review
description: Reviews civil PDF sheets for Caltrans-applicable pre-submittal QC or agency-comment triage; returns sheet-cited Must address, Should review and Recommendation / minor findings, a comment log and optional reviewer app. Preserves supplied agency checklists and explicitly requested legacy three-tier review. Use for "Caltrans plan check", "check sheets against the Caltrans checklist", "triage Caltrans comments", "use the legacy three-tier review". Ask for the governing agency and review basis when unclear; California alone does not establish Caltrans applicability. Do NOT use for neutral supplied-jurisdiction requirement-to-sheet review - use civil-jurisdiction-plan-review; for standard PDF callouts - use civil-pdf-markup-standards; for permit screening - use civil-ahj-screening; for grading surfaces - use civil-site-grading-viewer.
license: MIT
metadata:
  version: "1.0.0"
  author: Civil Engineering for Cowork
  category: civil-engineering
---

# Caltrans-style plan review

## Purpose

Give the engineer a complete, cited, prioritized comment log for a civil plan
set in minutes, so their time goes to judgment calls instead of hunting for
missing labels. The review is a quality aid before submittal or a triage of
agency comments; it never replaces the engineer of record's check or the
agency's review.

## Before you start

1. Read `references/firm-profile.md` (perspective, `standards`,
   `plan_review` categories and comment ID pattern),
   `references/professional-guardrails.md`,
   `references/output-conventions.md` and, if you will build the app,
   `references/cowork-app-conventions.md`.
2. Read `references/plan-review-checklist.md` and
   `references/finding-classification.md`.
3. Identify the **review basis**, in this order of preference:
   First confirm the governing agency and whether Caltrans criteria actually
   apply. A California location or firm default alone is not that evidence.
   For a neutral requirement-to-sheet review against supplied non-Caltrans
   criteria, name `civil-jurisdiction-plan-review` as the owner. If unavailable,
   say it has not run. Ask about ambiguous agency/basis requests. Preserve this
   skill's existing agency-checklist and comment-triage capabilities when the
   user explicitly requests its legacy three-tier workflow.
   - a checklist, standard or comment letter the user attached (for example,
     an agency plan check checklist or a Caltrans district comment letter);
   - documents the user names in their Microsoft 365 content;
   - the firm profile's `standards` list together with
     `references/plan-review-checklist.md` as a generic checklist.
   Say which basis you used at the top of the output. When the basis is the
   generic checklist, findings may say "checklist item" but must never cite a
   Caltrans section, standard plan number or manual chapter you did not read
   in a supplied document.
4. Identify the **mode**:
   - **Pre-submittal QC** - the user's own or a consultant's set, before it
     goes to the agency. Default.
   - **Agency comment triage** - the user supplies an agency comment letter
     or marked-up set; classify each comment, map it to sheets, and draft a
     response matrix.
   If the firm profile perspective is OWNER, comments are addressed to the
   consultant of record.

## Steps - pre-submittal QC

1. **Inventory the set.** List every sheet: sheet number, title, discipline,
   revision, date, scale. Compare against the sheet index on the title sheet.
   Missing, extra or mis-titled sheets are findings.
2. **Read every sheet.** Extract title block, general notes, callouts,
   labels, stationing, elevations, pipe data and detail references. Use OCR
   for scanned sheets and say which sheets were OCR'd. If a sheet is
   unreadable, list it under *Could not read* - never guess its content.
3. **Check each sheet** against the review basis using
   `references/plan-review-checklist.md` as a minimum. Typical checks:
   title block completeness, north arrow and scale, legend and abbreviations,
   stationing and alignment data, profile grades and vertical curves, pipe
   size, slope and invert continuity, detail and section callouts that point
   to a real sheet, standard plan references, quantities that tie to the
   plan, traffic handling and erosion control coverage.
4. **Check across sheets.** Callout references (detail 3 on C-5.1 exists and
   matches), matching elevations and inverts between plan and profile, match
   lines, stationing continuity, utility crossings with clearance noted, and
   consistent naming and units.
5. **Classify each finding** with `references/finding-classification.md`
   into the firm profile's three `plan_review.categories`. When unsure
   between two tiers, choose the higher one and say why.
6. **Write each comment** so the designer can act without asking: location
   (sheet, station or grid, callout), what is wrong or missing, the basis
   (checklist item or cited document), and the requested action. One issue
   per comment. Use the profile's `comment_id` pattern.
7. **De-duplicate.** Repeated issues on many sheets become one comment with
   a list of locations, not dozens of copies.
8. **Report throughput** honestly: sheets reviewed, sheets OCR'd, comments by
   tier. Do not claim time savings.

## Steps - agency comment triage

1. Parse the comment letter or markups into one row per agency comment, with
   the agency's own numbering preserved.
2. Map each comment to the sheet(s) and callout(s) it concerns.
3. Classify it into the three tiers and assign the responsible discipline.
4. Draft a **response** for each: "Revised - see sheet X", "Clarified - see
   note Y", or "Not revised - reason", written for the engineer to confirm.
   Never state the agency's comment is resolved.
5. Flag comments that look like new scope or a fee or schedule impact.

## Outputs

Produce, following `references/output-conventions.md`:

1. **Summary** - review basis, sheets reviewed, counts by tier, top five
   must-address items.
2. **Sheet inventory** table.
3. **Comment log** - columns: ID, tier, sheet, location, comment, basis /
   source, requested action, discipline, status (`Open`). Sort by tier, then
   sheet order from the profile's `sheet_order_hint`.
4. For agency triage, a **response matrix** - agency no., comment summary,
   tier, sheet, draft response, owner, status.
5. *Could not read*, *Open questions / assumptions*, *Sources reviewed*,
   footer.

If the user wants a file, produce an Excel workbook (Comment log, Sheet
inventory, Response matrix sheets).

### Optional reviewer app

Offer it when the set has more than about 10 sheets or more than 30
comments. Build it per `references/cowork-app-conventions.md`:

- Left: sheet list with comment counts per tier. Center: comment cards for
  the selected sheet, filterable by tier and discipline. Right: comment
  detail with editable status (`Open`, `In progress`, `Answered - pending
  review`, `Closed`, `Void`) and a reviewer note.
- Tier chips use three distinct, colorblind-safe styles (shape plus color).
- Summary bar: totals by tier and status; Export CSV of the comment log in
  the same columns as above.

## Quality bar

Before answering, check:

- Every comment cites a sheet and a basis. No basis, no comment.
- No invented standard plan, spec section, manual chapter or code numbers.
- Tier counts in the summary equal the rows in the log.
- Unreadable sheets are listed, not silently skipped.
- The footer says the review is a quality aid, not the engineer of record's
  check or an agency approval.

## Example prompts

- "Here's our 71-sheet PS&E set and the district's plan check checklist.
  Review it and give me must-address items first."
- "QC sheets C-1 to C-14 before we submit to the city; build me the
  reviewer app."
- "Triage this Caltrans comment letter against our plans and draft the
  response matrix."
