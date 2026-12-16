---
name: mep-design-coordination-review
description: Reviews design-stage Owner's Project Requirements (OPR), Basis of Design (BOD), MEP design narratives and coordination notes and builds a requirement-to-discipline traceability matrix with conflicts and open questions, with mechanical, electrical, plumbing and fire-protection variants. Use for "trace the OPR to the BOD", "check the MEP narratives against the OPR", "find conflicts between the mechanical and electrical narratives", "which OPR requirements have no design response". Do NOT use for equipment tag-table discrepancies - use mep-equipment-tag-check. Do NOT use for commissioning test evidence, deficiencies or O&M completeness - use mep-commissioning-evidence. Do NOT use for contractor submittals - use aec-submittal-review. Do NOT use for system sizing, load or hydraulic calculations, hazard classification or design approval - outside scope. If the user only says "review the MEP design" and supplies no OPR, BOD or narrative, ask which documents and disciplines to review before starting.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: building-systems
---

# MEP design coordination review

## Purpose

Trace each owner requirement through the Basis of Design (BOD) and the discipline design narratives,
and show where the chain breaks: a requirement with no design response, a design statement with no
owner source, or two disciplines describing the same item differently. The output is a coordination
draft for the engineers of record. It never sizes a system, interprets a code as satisfied or reads
as an approval.

## Before you start

1. Read `references/firm-profile.md`, `references/professional-guardrails.md`,
   `references/output-conventions.md` and `references/data-boundaries.md` and follow them.
2. Read `references/traceability-rules.md` for trace statuses, conflict rules and severity.
3. Select the role template(s) under `## Role templates` from the request and the disciplines in the
   documents. A multi-discipline request uses every matching template.

## Inputs

| Input | Required? | If missing |
| --- | --- | --- |
| OPR (with revision/date) | Required, critical | Continue from BOD and narratives, set every OPR cell to `OPR not supplied`, and mark the result `Incomplete - critical input missing`. |
| BOD (with revision/date) | Required, critical | Trace OPR to narratives only and state the gap. |
| Discipline design narratives (M, E, P, FP) | Required for the disciplines reviewed | List the discipline as not reviewed. |
| Coordination notes, meeting records, prior comments | Optional | Note absence in the input-coverage ledger. |
| Referenced lists the BOD relies on (load list, fixture schedule, standard edition, AHJ) | Optional, but record each | Never reconstruct; record `Not supplied` and raise an open question. |

## Workflow

1. Register every document: title, discipline, revision, date. A missing revision or date stays
   missing. Two revisions of one document with no stated supersession is itself a finding.
2. Extract every OPR requirement and every BOD requirement with its stable ID (OPR-xx, M-xx, E-xx,
   P-xx, FP-xx or the source's own IDs). Do not merge or renumber source IDs.
3. Link each BOD requirement to its OPR reference and each to the narrative statements that respond
   to it. Assign one trace status per row from `references/traceability-rules.md`.
4. Compare the same item (equipment tag, room, power branch, system) across disciplines. Where two
   sources state different values or arrangements, record a conflict with both statements and both
   citations. Do not pick a winner.
5. Record items the documents defer ("per load list", "edition per AHJ", "to be determined by the
   engineer of record") as open questions. Never fill them from typical practice.
6. Apply each selected role template's checks and add its required columns or sections.
7. Assign severity using the output conventions. Life safety, emergency or standby power to
   life-safety or critical equipment, isolation or pressurization, and fire protection gaps are
   Critical when two sources conflict.
8. Build the input-coverage ledger and open questions, then the footer.

## Output

1. **Summary** (3 to 6 lines): documents reviewed, counts by trace status, critical conflicts.
2. **Requirement traceability matrix**: `ID | OPR ref | BOD ref | Discipline | Requirement (short) |
   Design response (narrative ref) | Trace status | Evidence class | Source`.
   Trace status is one of `Traced`, `No OPR source`, `No BOD response`, `Conflict`, `Unclear`.
3. **Conflicts and gaps**: `ID | Item | Statement A (source) | Statement B (source) | Severity |
   Resolving role`.
4. **Role-specific sections** required by the selected role templates.
5. **Input coverage** ledger (per `references/data-boundaries.md`).
6. **Open questions / assumptions**, each with the role who should answer.
7. **Sources reviewed** with revision and date, and review limits.
8. Footer: `Draft for professional review - not a professional determination.`

## Boundaries

- Do not size, select or calculate anything: no loads, airflows, pressures, fixture units, pipe or
  duct sizes, generator capacity or sprinkler densities beyond quoting a supplied value.
- Do not assign a fire protection hazard classification, occupancy or standard edition that the
  documents do not state.
- Never write that a design is approved, adequate, compliant or coordinated as a final status. Use
  "appears consistent with [source]" or "conflicts with [source]".
- Equipment tag, capacity or power discrepancies inside equipment tables: hand off to
  `mep-equipment-tag-check`. Commissioning test records, deficiencies, O&M or training: hand off to
  `mep-commissioning-evidence`. Contractor product submittals: hand off to `aec-submittal-review`.
  Say which skill owns it in one line and do not perform that work.

## Role templates

- Mechanical engineer: HVAC, ventilation, pressurization, exhaust, redundancy (N+1), humidity or
  heating/cooling plant requests - `references/roles/mechanical-engineer.md`.
- Electrical engineer: normal, emergency, life safety, equipment branch or standby power, generator,
  load list or service requests - `references/roles/electrical-engineer.md`.
- Plumbing engineer: domestic water, hot water, fixture units, backflow, sanitary or medical gas
  requests - `references/roles/plumbing-engineer.md`.
- Fire protection engineer: sprinkler, standpipe, fire pump, fire alarm, AHJ or standard edition
  requests - `references/roles/fire-protection-engineer.md`.

## Quality checks

- Every OPR and BOD ID in the inputs appears in the matrix or in the ledger as skipped with a reason.
- Every conflict row cites both sources; no row resolves a conflict silently.
- No number appears that is not in a supplied source; no hazard class or standard edition is invented.
- A missing OPR or BOD produces `Incomplete - critical input missing`, never "no issues found".
- No approval, compliance or adequacy wording; the footer is present.
