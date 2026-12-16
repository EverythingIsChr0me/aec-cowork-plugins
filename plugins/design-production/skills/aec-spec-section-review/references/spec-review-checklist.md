# Specification review checklist and severity guide

Use with the format in the `specifications` section of
`references/firm-profile.md`. General industry practice in this file guides
what to check; it is never cited as a project requirement.

## 1. Format and structure

- [ ] Section number and title match in the header, footer, body and table
      of contents.
- [ ] All parts named in the profile's `section_parts` are present, or the
      absence is intentional (for example, a products-only section).
- [ ] Articles appear in a consistent order across sections.
- [ ] Paragraph numbering is continuous with no skipped or duplicate letters
      or numbers.
- [ ] "End of Section" marker present; no text after it.
- [ ] Section date or issue matches the set being reviewed.

## 2. Internal conflicts

Within one section:
- [ ] Products in Part 2 match what Part 3 installs (type, size, finish).
- [ ] Performance requirements in Part 1 are not contradicted by a listed
      product or a prescriptive Part 2 requirement.
- [ ] Submittals listed in Part 1 cover what quality assurance, testing and
      closeout articles require (samples, test reports, certificates,
      warranties).
- [ ] Warranty period in the warranty article matches any period stated
      elsewhere in the section.
- [ ] Tolerances, quantities and units are stated once, or stated
      consistently.

Between sections:
- [ ] The same product or work is not specified in two sections with
      different requirements.
- [ ] Testing, inspection and commissioning responsibilities are assigned
      once and consistently.
- [ ] Warranty, extra-stock, training and closeout requirements are
      consistent with the general requirements sections.
- [ ] Related-sections lists are reciprocal where the work interfaces.

Spec vs drawings (only if drawings are supplied):
- [ ] Products, sizes, ratings and finishes on schedules and notes match the
      specification.
- [ ] Drawing notes do not introduce requirements absent from or contrary to
      the specification.
- [ ] Items shown on drawings have a specification section that covers them.

## 3. Stale references

- [ ] Every cited section number exists in the table of contents with the
      same title.
- [ ] No legacy numbering (for example, five-digit section numbers in a set
      that otherwise uses six-digit numbers) unless the whole set uses it.
- [ ] Every standard cited in the text appears in the references article,
      and every standard listed there is used in the text.
- [ ] Standards show an edition or date where the set's convention requires
      one; editions are consistent across sections.
- [ ] Standards that may be withdrawn, superseded or renamed are flagged
      `Verify current edition`. The skill cannot confirm status from the
      documents; do not supply a replacement.
- [ ] Manufacturer names, model numbers and product lines are flagged for
      confirmation if they look discontinued or inconsistent; do not
      substitute.
- [ ] Code or regulation references are flagged for the design professional
      to confirm the adopted edition with the authority having jurisdiction.
- [ ] No editor's notes, specifier notes, "retain/delete" instructions,
      bracketed options, `<insert>` markers or highlighted text remain.
- [ ] No other project's name, client, location or room numbers remain.

## 4. Coordination

- [ ] Work described as "by others", "in another section" or "under another
      division" names the section, and that section picks it up.
- [ ] Interfaces are assigned: supports and anchorage, power and
      disconnects, controls and wiring, firestopping and penetrations,
      access panels, housekeeping pads, flashing and sealants, painting of
      exposed items, temporary protection, cleaning.
- [ ] Equipment that needs startup, testing, balancing or commissioning has
      a section that requires it and names who does it.
- [ ] Owner-furnished or owner-furnished/contractor-installed items state
      receiving, storage, installation and connection responsibilities.
- [ ] Allowances, alternates and unit prices referenced in technical
      sections match the procurement or general requirements sections.
- [ ] Submittal procedures, mock-ups and quality control requirements match
      the general requirements sections.
- [ ] Delegated-design requirements state the performance criteria and the
      submittal and review process.

## 5. Owner requirements (owner mode)

- [ ] Each requirement in the owner documents supplied (for example, a
      basis of design, owner's project requirements or user requirements
      specification) that should appear in the specs is found, with
      citations to both.
- [ ] Specs do not relax an owner requirement without a documented
      decision.
- [ ] Owner deliverables listed in the profile (for example, acceptance
      tests, turnover packages, training, commissioning support) are
      required in the specs and assigned.
- [ ] Items touching quality-critical areas or systems named in the profile
      are flagged for the responsible quality reviewer.

## Severity guide for specification issues

Uses the shared scale in `references/output-conventions.md`. Examples are
typical, not rules; state the reason for each rating.

| Severity | Typical specification issues |
| --- | --- |
| 1 Critical | Conflict or gap affecting life safety, fire rating, structural capacity, or a regulated or quality-critical system; a required section missing entirely; a requirement that would stop work or fail an inspection if built as written. |
| 2 Major | Conflict between sections or with drawings likely to cause an RFI, change or rework; "or equal" without criteria on a significant product; unassigned interface work; missing testing or commissioning responsibility; a stale reference that changes a requirement. |
| 3 Minor | Title mismatch, undated standard, references-article gaps, inconsistent terminology, ambiguous phrase with low cost risk, leftover editor's note in a non-technical paragraph. |
| 4 Observation | Style, plain-language and consistency suggestions; no change to requirements. |

Raise severity one level when the same issue repeats across many sections or
when the set is about to be issued for bid or construction. Do not lower a
severity to shorten the list.

## Suggested edit rules

- Quote the exact text being changed.
- Keep edits minimal; do not rewrite a paragraph to fix one phrase.
- Use placeholders for anything requiring a decision:
  `[specifier to insert standard and edition]`,
  `[designer to confirm value and units]`,
  `[specifier to name section number and title]`,
  `[owner to confirm requirement]`.
- Never insert a standard number, code section, product, value or section
  number the documents do not already contain.
