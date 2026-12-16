---
name: production-information-delivery-check
description: Checks a design-production information delivery against supplied information requirements, a BIM execution plan (BEP) or exchange requirements, using drawing registers and exported model-attribute or COBie tables, and produces a required-versus-delivered matrix for file and sheet naming, metadata fields, revisions and missing or empty fields. Not certification of a model or formal ISO 19650 compliance. Use for "check the COBie export against the EIR", "required versus delivered attributes", "check naming against the BEP", "does the register match the model revisions". Do NOT use for document distribution, transmittals or supersession - use controls-document-register. Do NOT use for clash or coordination issue triage - use production-bim-issue-triage. Do NOT use for certifying a model or declaring standard compliance - outside scope. If the user only says "check the deliverables" without naming requirements or exports, ask which requirement document and which export to compare before starting.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: design-production
---

# Information delivery check

## Purpose

Show, field by field and file by file, what the supplied information requirements ask for and what
the supplied register and attribute exports actually deliver, so the delivery team can fix gaps
before an information exchange. The skill compares tables; it does not open native models, certify
a delivery or declare conformity with any standard.

## Before you start

1. Read `references/firm-profile.md` (numbering, disciplines, glossary),
   `references/professional-guardrails.md`, `references/output-conventions.md` and
   `references/data-boundaries.md` and follow them throughout.
2. Read `references/delivery-check-rules.md` for requirement extraction, result codes and naming
   checks.
3. Select a role template from `## Role templates` if the request signals one.

## Inputs

Required:
- The requirement source: information requirements, exchange requirements, BEP section, naming
  convention or attribute schedule, with document ID and revision (critical). If absent, ask for it;
  do not substitute a default standard, typical COBie field list or another project's convention.
- At least one delivered table: drawing or document register, model-attribute export, COBie sheet
  export (for example Type, Component, Space) as CSV or XLSX. If absent, ask and stop.

Optional:
- Model export metadata (file names, revision, export date), prior check results, the exchange or
  milestone name. Missing revisions or dates stay `missing`.

Native model files without a table export cannot be read reliably here; ask for an attribute or
COBie export. Do not report a successful parse.

## Workflow

1. **Inventory inputs**: each document or table, revision, export date, row and column counts,
   unreadable tabs or columns. Unknown totals stay `unknown`.
2. **Extract requirements** from the supplied requirement source only, one row per required field,
   naming rule or revision rule, citing clause or table row. Mark anything you inferred as an
   Assumption.
3. **Check field presence and completeness**: for each required field, is the column present, and
   for which rows or asset types is it empty or a placeholder (for example `n/a`, `TBC`, `0`)? A
   required field empty for an entire asset type or category is a Critical finding.
4. **Check naming**: test each file, sheet or object name against the supplied convention's fields,
   order, delimiters and allowed codes. Quote the name and the failing part.
5. **Check revisions**: compare the revision of each file or sheet in the register with the
   revision in the model export or title data. Show both values; do not pick one.
6. **Record controls**: list required fields that are present and populated as `Delivered`, so the
   reader sees what passed.
7. **Summarize** counts by result code and the items blocking the exchange.

## Output

1. **Summary** (three to six lines) naming the exchange and the requirement source revision.
2. **Required-versus-delivered matrix** with columns: ID, Requirement (field, naming or revision
   rule), Requirement source (doc, clause or row), Applies to (asset type, sheet set, file set),
   Delivered evidence (table, column, rows), Result (`Delivered`, `Missing`, `Partially populated`,
   `Naming non-conforming to supplied convention`, `Revision mismatch`, `Not checkable from inputs`),
   Severity, Rows affected, Source.
3. **Naming exceptions**: ID, Name as delivered, Failing part, Rule cited, Source.
4. **Revision mismatches**: ID, File or sheet, Register revision and source, Model export revision
   and source, Decision owner (role).
5. **Input coverage** ledger as defined in `references/data-boundaries.md`.
6. **Open questions / assumptions**, **Sources reviewed** and the footer
   `Draft for professional review - not a professional determination.`

If the user asks for a file, produce an Excel workbook with sheets Matrix, Naming, Revisions,
Sources (header row frozen, filters on).

## Boundaries

- Never state that a model, delivery or project is compliant, certified, conforming or accepted
  against ISO 19650, a national annex, COBie or any other standard. Write "matches the supplied
  requirement row" or "does not match", and name the reviewer role who confirms.
- The check covers only the supplied tables and requirement text, never the whole model; say so.
- Never invent required fields, codes or naming fields not in the supplied requirement source.
- Document distribution, transmittals, superseded copies and who received what: hand off to
  controls-document-register.
- Clash or coordination issue exports: hand off to production-bim-issue-triage.
- Never claim to have updated a model, register or common data environment.

## Role templates

- BIM manager (signals: "EIR", "BEP", "exchange information requirements", "handover data",
  "COBie", "information delivery milestone", "check the delivery team's attributes"):
  `references/roles/bim-manager.md`.

## Quality checks

- Every requirement row is traced to a supplied clause or table row.
- Every Missing or Partially populated result names the asset type or rows and counts affected.
- Revision mismatches show both values with sources and no winner.
- At least the populated required fields appear as `Delivered` (controls are visible).
- No compliance, certification or acceptance claim; input coverage and footer present.
