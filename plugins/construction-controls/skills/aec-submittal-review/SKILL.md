---
name: aec-submittal-review
description: Reviews construction submittals - product data, shop drawings, samples and test reports - against the governing specification section and drawings. Builds a requirement-by-requirement compliance table (Part 1 submittal requirements, Part 2 products and performance criteria, referenced standards as the spec cites them), marks each item Complies, Deviates, Not shown or Unclear with citations, drafts review comments, and recommends an action code from the firm profile for the reviewer to decide. Use for "review this submittal", "check these shop drawings against the spec", "does this product data meet the specification", "what action code should this get". Do NOT use for questions about the documents themselves - use aec-rfi-assistant; for pricing a substitution or change - use aec-change-order-analysis; for reviewing a spec section on its own - use aec-spec-section-review; for design drawing QA/QC - use aec-design-qaqc-review.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: construction
---

# Submittal review

## Purpose

Give the submittal reviewer a traceable, line-by-line comparison of what the
specification requires and what the submittal shows, so the reviewer can
decide the action quickly and send precise comments. The recommendation is
always for the reviewer; it is never the final action.

## Before you start

1. Read `references/firm-profile.md` for perspective, `numbering.submittal`,
   `submittal_action_codes`, `specifications`, disciplines and glossary. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/submittal-review-checklist.md`.
3. Confirm the reviewer's role from the request or documents: design
   professional reviewing for conformance with design intent, contractor
   pre-reviewing before forwarding, or owner. If it is unclear and it changes
   the answer, ask once.
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - the submittal package (transmittal, product data, shop drawings, samples
     description, certificates, test reports, calculations)
   - the governing specification section(s), including Division 01
     submittal and substitution procedures if the user has them
   - related drawings and schedules (equipment, door hardware, finish or
     fixture schedules)
   - addenda, ASIs, bulletins and answered RFIs that modify the requirements
   - previous review comments, if this is a resubmittal
   If no specification is available in the files or the user's Microsoft 365
   content, do not assess compliance. Extract the submitted values into the
   table, mark every result `Unclear`, and ask for the section.

## Steps

1. **Identify the submittal.** Record the number (per `numbering.submittal`,
   or `TBD`), spec section, revision, type, and the products or items it
   covers. Confirm it was filed under the right section. For a resubmittal,
   list each prior comment and whether this revision addresses it.
2. **Check completeness.** List every item the spec's Part 1 submittal
   article requires (for example, product data, shop drawings, samples,
   qualification statements, certificates, warranties, closeout or
   commissioning data). Mark each `Provided`, `Partial` or `Missing`, with
   citations.
3. **Build the requirement list** from the documents, one requirement per
   row, citing section and paragraph:
   - Part 1 quality assurance (qualifications, certifications, mockups)
   - Part 2 manufacturers and basis of design, products, materials,
     performance criteria, ratings, finishes, accessories, and source
     quality control
   - referenced standards, quoted exactly as the spec cites them, including
     edition or year only if stated
   - Part 3 items only where they require submittal content (for example,
     installation instructions or field test plans)
   - drawing schedule data and any modifications by addenda, ASIs or RFIs
   Use only requirements that appear in the supplied documents. General
   knowledge may suggest what to look for, but it is not a requirement.
4. **Find the submitted value** for each requirement and cite the submittal
   page or sheet. On cut sheets with several models or options, use only what
   is clearly marked as selected; if nothing is marked, the result is
   `Unclear`. Show unit conversions when units differ.
5. **Assign a result** using the definitions in the checklist: `Complies`,
   `Deviates`, `Not shown` or `Unclear`. Never state that a product or
   standard is equivalent. If the submittal cites a different standard,
   edition, rating or test method than the spec, mark `Deviates` or
   `Unclear` and name who must judge equivalence.
6. **Separate declared and undeclared deviations.** List deviations the
   submitter identified, then those found in review. If the product is not a
   named manufacturer or basis-of-design item, flag it as a possible
   substitution and point to the substitution procedure in the supplied
   documents; do not treat it as accepted.
7. **Note coordination items** visible in the submittal, such as electrical
   characteristics, weights, dimensions, clearances, connection sizes or
   interfaces with other trades. Assign each to a discipline code from the
   firm profile. This is a flag list, not a design check.
8. **Recommend an action code.** Choose the code from the firm profile's
   `submittal_action_codes` whose *meaning* fits the results, using the
   mapping in the checklist. State the rationale in two to four lines, the
   row IDs that drive it, and a confidence level. Label it
   "Recommended action (for reviewer decision)". Never write approved,
   accepted or certified, and never imply a review stamp.
9. **Draft review comments** for the transmittal: one per issue, tied to a
   row ID, citing the requirement, and saying what the submitter must
   provide or correct.

## If the firm profile says you are the owner

- Add owner requirement sources the user supplies (for example, a user
  requirements specification, basis of design or owner's project
  requirements). Cite them, and label them owner requirements unless the
  contract incorporates them.
- Flag items that may touch a GMP (good manufacturing practice) area, a
  direct-impact system, room classification, cleanroom finishes, HVAC
  serving classified rooms, qualified utilities, product-contact materials
  or monitoring instruments. Where the profile defines a Quality hold code,
  recommend it for those items and route them to Quality review. You flag
  possible GMP impact; you never decide it.
- Check that commissioning and qualification (C&Q) documentation the spec
  requires is present: for example, material certificates, FAT/SAT plans,
  calibration data and turnover documentation.
- Where the design professional of record has already reviewed the
  submittal, compare your findings with their comments and list any gaps.

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **Review summary** block using the template in
   `references/submittal-review-checklist.md`, including the recommended
   action, rationale and confidence.
2. **Completeness check** with columns: ID, required item, spec citation,
   status (Provided / Partial / Missing), submittal citation.
3. **Compliance table** with columns: ID, requirement, spec citation,
   submitted value, submittal citation, result (Complies / Deviates /
   Not shown / Unclear), severity, note. Severity uses the scale in
   output-conventions and applies to every row that is not `Complies`.
4. **Deviations and coordination items** with columns: ID, item, declared
   by submitter (Yes / No), discipline, related row ID, who must confirm,
   source.
5. **Draft review comments** with columns: comment no., comment, related
   row ID, severity, action required by.
6. **Open questions / assumptions**, **Sources reviewed** (state the review
   limits, for example "drawings not provided"), and the footer.

If the user asks for a file, produce a Word review memo and an Excel workbook
with one sheet per table. Never add a stamp, seal or signature block that
suggests a completed review.

## Quality bar

Before you answer, check the draft against
`references/submittal-review-checklist.md` and fix anything that fails. A
review is not ready if any requirement lacks a spec citation, any submitted
value lacks a submittal citation, a standard number or clause appears that is
not in the supplied documents, or the recommendation reads like a final
action.

## Example prompts

- "Review this air handling unit submittal against the attached Section and
  the mechanical schedule on M-601. What action code would you recommend?"
- "Here's the resubmittal for the overhead coiling doors and our previous
  comments. Did they address everything?"
- "Check this epoxy flooring product data against the finish spec and list
  the deviations as review comments."
