---
name: aec-spec-section-review
description: Reviews specification sections or a full project manual for internal conflicts (between parts, sections or drawings), stale references (section numbers or titles not in the TOC, undated or possibly superseded standards, leftover editor's notes), missing coordination between sections and disciplines, and ambiguous language such as "as required", "or equal" without criteria and "by others". Produces an issues table with location, severity, quoted text and suggested edit, plus a cross-reference check. For an owner, also checks specs against owner requirements documents and flags quality-critical items. Use for "review this spec section", "check the project manual", "find stale references", "QC the specs before we issue". Do NOT use for contractor submittals - use aec-submittal-review; for consolidating reviewer comments or a stage QA/QC checklist - use aec-design-qaqc-review; for asking the designer a question - use aec-rfi-assistant.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: design
---

# Specification section review

## Purpose

Find the problems in a specification that cause RFIs, change orders and
disputes later - conflicts, stale references, gaps between sections and
language a bidder can read two ways - and give the specifier a located,
ranked, ready-to-edit list.

## Before you start

1. Read `references/firm-profile.md`, especially `specifications` (format
   and section parts), `disciplines`, `contracts`, `numbering` and
   `glossary`, and `delivery.owner_documents` if present. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/spec-review-checklist.md` and
   `references/ambiguous-language-patterns.md`.
3. Confirm the scope: which sections, which issue (for example, 100% CD or
   addendum 2), and whether this is a single-section check or a project
   manual sweep. Large sets are processed in batches by division with
   continuous IDs.
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - the specification sections to review (editable text is best; PDF works)
   - the project manual table of contents, to check section cross-references
   - the general requirements sections (Division 01 or equivalent) for
     submittals, quality, references and closeout, if supplied
   - drawings or a drawing index, if the user wants spec-to-drawing checks
   - owner requirements documents (owner mode)

## Steps

1. **Inventory the set.** List each section reviewed with number, title,
   date or issue and page count, as printed. Note sections referenced but not
   supplied.
2. **Check format.** Compare each section with the profile's
   `specifications.format` and `section_parts`: parts present, articles in a
   consistent order, paragraph numbering continuous, header and footer
   section number and title matching the body.
3. **Find internal conflicts** using the checklist: Part 1 vs Part 2 vs
   Part 3 within a section; one section vs another (duplicate or
   contradictory scope, different warranty periods, different testing or
   submittal requirements); spec vs drawings if supplied. Quote both sides
   with citations. Apply an order of precedence only if a supplied contract
   document states one, and cite it.
4. **Check references.** Build the cross-reference check: every section
   number and title cited in the text against the table of contents; every
   standard cited in the text against the section's references article, and
   vice versa. Flag undated standards, inconsistent editions between
   sections, legacy section numbering, references to documents not in the
   set, product names or model numbers that need confirmation, and leftover
   editor's notes, brackets or another project's name. You cannot confirm
   whether a standard is current or withdrawn from the documents alone; flag
   it as `Verify current edition` with Low or Medium confidence and route it
   to the specifier. Never supply a replacement standard number or edition.
5. **Find missing coordination**: work "by others" or "in another section"
   with no section that picks it up; interfaces such as supports, power,
   controls, firestopping, access, testing and startup that no section
   assigns; submittal, quality and closeout requirements that differ from
   the general requirements; owner-furnished items without a receiving and
   installation responsibility.
6. **Find ambiguous language** using the pattern list. Quote the phrase,
   explain the two readings or the missing criterion, and suggest an edit.
7. **Rate severity** with the scale in `references/output-conventions.md`
   and the spec-specific guide in the checklist. Assign each issue to a
   discipline using the profile's codes.
8. **Write suggested edits** as "Replace '[quoted text]' with '[new text]'"
   or "Add after [paragraph]: '[new text]'". Where the fix needs a design
   decision, a standard, a value or a product, use a bracketed placeholder
   such as `[specifier to insert standard and edition]` instead of a value.
9. **Summarize** counts by severity and issue type, and the top five issues
   to fix before issue.

## If the firm profile says you are the owner

The owner is reviewing the designer's specifications, not editing its own.

- Frame each suggested edit as a review comment to the designer of record,
  so the issues table can feed the comment log in aec-design-qaqc-review.
- Check the specs against the owner documents named in the profile (for
  example, a basis of design or user requirements specification) where
  supplied: owner requirements missing from the specs, or specs that relax
  them. Cite both documents.
- Check that owner-side deliverables the profile lists (for example,
  factory and site acceptance tests, turnover documentation, commissioning
  support, training) are actually required somewhere in the specs.
- Flag any item that touches a quality-critical area, direct-impact system
  or qualified utility named in the profile for the responsible quality
  reviewer. Flag only; do not decide impact.

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **Summary** with counts by severity and type and the top five issues.
2. **Issues table** with columns: ID, section (number and title), location
   (part, article, paragraph, page), issue type, severity, issue, quoted
   text, suggested edit, discipline, confidence, source. Issue types:
   `Conflict`, `Stale reference`, `Missing coordination`, `Ambiguous
   language`, `Placeholder or editor's note`, `Format`, `Owner requirement`.
3. **Cross-reference check table** with columns: ID, referenced item
   (section or standard as cited), where referenced, result (`Found`,
   `Not in TOC`, `Title mismatch`, `Not in references article`, `Listed but
   not used`, `Verify current edition`, `Not verifiable from documents
   provided`), note, source.
4. **Open questions / assumptions**, **Sources reviewed** (including the
   limits of the review), and the footer.

If the user asks for a file, produce an Excel workbook (sheets: Issues,
Cross-references, Sections reviewed) or a Word comment memo, named with the
profile's `numbering.file_name` pattern.

## Quality bar

Before you answer, check:

- Every issue quotes the text and cites section, paragraph and page.
- No standard, code, section number or edition is supplied by the skill;
  replacements are placeholders for the specifier.
- Conflicts show both sides; no winner is picked without a cited precedence
  clause.
- Severities follow the shared scale; nothing is rated Critical without a
  stated reason.
- The review limits are stated (sections, drawings and references not
  supplied).
- No statement says the specification complies with a code or standard.

An issue without a location and a suggested edit is not ready.

## Example prompts

- "Review Section 08 71 00 Door Hardware against the hardware sets on the
  drawings and the TOC."
- "Sweep Divisions 22 and 23 for stale references and 'by others' gaps
  before we issue for bid."
- "Check our designer's HVAC specs against the basis of design and flag
  anything that needs Quality review."
