---
name: production-bim-issue-triage
description: Triages exported BIM clash and coordination issue reports (CSV, XLSX or PDF) during design production into one deduplicated issue register with location, discipline, owner, source issue and object IDs, status and status conflicts between exports. Use for "triage this clash report", "merge these two issue exports", "deduplicate the coordination issues", "build an issue register from the clash export", "who owns each open clash". Do NOT use for running geometric clash detection or editing a native model - outside scope. Do NOT use for native BCF files without a CSV or XLSX export - outside scope; ask for an export. Do NOT use for documented structural load, support or opening interfaces - use struct-interface-review (not available in this install). Do NOT use for consolidating design review comments - use aec-design-qaqc-review. If the user only says "the issues" and does not say whether they are clash/issue exports or reviewer comments, ask which one before starting.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: design-production
---

# BIM issue triage

## Purpose

Turn one or more exported clash or coordination issue reports into a single deduplicated issue
register that a coordination meeting can work from: one row per real issue, every source ID kept,
location, discipline, owner and status shown, and contradictions between exports made visible.
The skill reads exported rows only. It does not detect clashes, inspect geometry or change a model.

## Before you start

1. Read `references/firm-profile.md` (disciplines, numbering, glossary),
   `references/professional-guardrails.md`, `references/output-conventions.md` and
   `references/data-boundaries.md` and follow them throughout.
2. Read `references/issue-register-rules.md` for the matching, status and ID rules.
3. Select a role template from `## Role templates` if the request signals one.

## Inputs

Required:
- At least one clash or issue export (CSV, XLSX or text-readable PDF) with, where available, a stable
  issue ID, object or element IDs, location (level, grid, zone, room), discipline or model, assignee
  and status. If none is supplied, ask for it and stop.
- The export date or run date of each file. If missing, keep it `missing`; do not infer order from
  file names, and do not say which status is newer.

Optional:
- Model or federation list (model names, discipline codes, revision), responsibility matrix or
  coordination plan naming owners. If missing, leave Owner blank or as given in the export and list
  it under open questions.
- Prior issue register, to carry forward register IDs.

If the user supplies native BCF, native model or clash test files only, say they cannot be read
reliably here and ask for a CSV or XLSX export of the issues. Do not report a successful parse.

## Workflow

1. **Inventory the exports.** For each file record tool or source name as printed, export date, row
   count, columns present and unreadable pages, tabs or columns. Unknown totals stay `unknown`.
2. **Normalize** each row into the register fields in `references/issue-register-rules.md`. Copy
   issue IDs and object IDs exactly. If a row has no object ID, write `Not stated in export`; never
   construct, guess or borrow an ID from a similar row.
3. **Deduplicate** using the matching rules: the same source issue ID in two exports, or the same
   pair of object IDs at the same location, is one register row with every source ID listed. Similar
   wording alone is not a match. Keep rows with different object IDs, locations or grid references
   separate even if the description text is the same, and cross-reference them as `Related`.
4. **Compare status and owner across exports.** Where the same issue has incompatible statuses
   (for example, `Resolved` in one export and `Active` or `New` in another) or two different owners,
   mark the row `Status conflict - confirm` (rate it Critical in the triage when the later export
   date is unknown or the issue is open in either export) and show both values with sources. Do not
   pick a winner.
5. **Assign discipline and owner** from the export, model name or supplied responsibility matrix,
   citing which. If none supports it, write `Unassigned` and add an open question.
6. **Rate triage priority** with the shared severity scale, based only on export evidence (status
   conflict, open status, missing owner, repeat across exports, stated priority). Do not rate
   geometric severity or clearance; the export does not prove it.
7. **Summarize** counts: source rows, register rows, merged duplicates, related-but-distinct rows,
   status conflicts, rows without object IDs, unassigned rows.

## Output

1. **Summary** (three to six lines).
2. **Issue register** with columns: Register ID, Source issue IDs (file and ID), Object IDs,
   Location, Discipline, Owner, Status (per export), Triage priority, Description (short),
   Merge note (`Merged n`, `Related to <ID>`, `Single`), Evidence class, Source.
3. **Status and owner conflicts** with columns: ID, Register ID, Export A value and source, Export B
   value and source, Why it matters, Decision owner (role).
4. **Unassigned or incomplete rows**: Register ID, missing field, what is needed, who should supply it.
5. **Input coverage** ledger as defined in `references/data-boundaries.md`.
6. **Open questions / assumptions**, **Sources reviewed** (with export dates), and the footer
   `Draft for professional review - not a professional determination.`

If the user asks for a file, produce an Excel workbook with sheets Register, Conflicts, Incomplete,
Sources (header row frozen, filters on).

## Boundaries

- Never claim to detect, verify, measure or resolve a clash, and never say a clash is "real", "false"
  or "cleared" from geometry. Report only what the export states, attributed to the export.
- Never edit, update or write back to a model, issue tracker or common data environment. Never say
  a status was changed or an issue was assigned in a system.
- Running clash detection, setting clash tests or tolerances, or editing a native model: outside
  scope. Say so in one line and offer to triage the exported results instead.
- Native BCF parsing: outside scope in this install; ask for a CSV or XLSX export.
- Documented structural load, support or opening interfaces: belongs to struct-interface-review,
  which is not available in this install. Say so; do not perform the structural review.
- Consolidating reviewer design comments or markups: hand off to aec-design-qaqc-review.
- Checking delivered model attributes, naming or COBie fields against requirements: hand off to
  production-information-delivery-check.

## Role templates

- BIM modeler (signals: "my issues", "issues assigned to my model", "what do I need to fix in my
  discipline model"): `references/roles/bim-modeler.md`.
- BIM coordinator (signals: "coordination meeting", "federated clash report", "merge exports",
  "issue owners across trades"): `references/roles/bim-coordinator.md`.

## Quality checks

- Every source row appears in exactly one register row; source rows = register rows + merged
  duplicates (reconciled in the summary).
- Every repeated source issue ID is merged; no two rows were merged on similar text alone.
- No object ID, owner, location or date appears that is not in a supplied file.
- Every status conflict shows both values with sources and no chosen winner.
- No sentence claims clash detection, geometric verification or a model edit.
- Input coverage lists every export, including unreadable parts; footer present.
