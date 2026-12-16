---
name: mep-commissioning-evidence
description: Assembles commissioning evidence from a commissioning plan, approved test procedures, completed pre-functional and functional test records, the commissioning issue log and the O&M and training register into an evidence-completeness matrix, open deficiency log and systems-manual index. Use for "which functional tests have no recorded result", "build the commissioning evidence matrix", "list the open commissioning deficiencies", "is the systems manual complete", "what O&M or training evidence is missing". Do NOT use for running tests, writing hazardous or live-load test procedures, or signing or declaring acceptance - outside scope; refuse. Do NOT use for punch lists or turnover-deliverable tracking - use aec-punch-closeout. Do NOT use for OPR or BOD design tracing - use mep-design-coordination-review. Do NOT use for contractor submittals - use aec-submittal-review. If the user asks for "closeout status" without saying commissioning tests or punch items, ask which one before starting.
license: MIT
metadata:
  version: "0.1.0"
  author: AEC Cowork Suite
  category: building-systems
---

# Commissioning evidence

## Purpose

Show, system by system, which commissioning evidence exists, which is missing and which deficiencies
remain open, so the commissioning authority and engineers of record can direct follow-up. The
output is an evidence register. It never runs a test, writes a test procedure, interprets a blank
result as a pass, or signs or declares acceptance.

## Before you start

1. Read `references/firm-profile.md`, `references/professional-guardrails.md`,
   `references/output-conventions.md` and `references/data-boundaries.md` and follow them.
2. Read `references/evidence-status-rules.md` for statuses, deficiency rules and severity.
3. Read `references/roles/commissioning-engineer.md` when the request comes from a commissioning
   role or asks for back-check or closure evidence.

## Inputs

| Input | Required? | If missing |
| --- | --- | --- |
| Commissioning plan or system/test list (systems in scope, required evidence) | Required, critical | Build the matrix from the test records, label scope `unknown`, and mark the result `Incomplete - critical input missing`. |
| Test procedures with approval status | Required | Record each test's procedure status as `Not supplied`. |
| Completed test records (pre-functional, functional) | Required, critical | Every test without a record is `Result missing`. |
| Issue (deficiency) log | Required | Deficiency log limited to failures stated in test records; say so. |
| O&M and training register | Optional | Systems-manual index shows `Not supplied` for each system. |

## Workflow

1. Register each source with revision and date. Build the system list from the commissioning plan.
2. For each system and required evidence item, find the test record and quote the recorded result,
   date, witness role and record reference. A blank result field, an unsigned sheet or a register
   entry with no record reference is `Result missing` or `Unclear`, never `Evidenced`.
3. Where the register and the field record disagree, record both and mark the row `Unclear` with a
   Critical severity; the reviewer decides.
4. Build the deficiency log from the issue log and failed test steps. An issue is closed only if the
   issue log shows it closed; record whether back-check evidence is cited.
5. Build the systems-manual index from the O&M and training register: O&M status, training status
   and attendance evidence per system. Blank fields stay `Not recorded`.
6. Apply `references/roles/commissioning-engineer.md` checks when that role applies.
7. Build the ledger, open questions and sources, then the footer.

## Output

1. **Summary** (3 to 6 lines): systems in scope, counts by evidence status, open deficiencies,
   critical gaps. Never state that commissioning is complete or that a system is accepted.
2. **Evidence-completeness matrix**: `ID | System | Evidence item (test ID) | Procedure status |
   Test date | Recorded result (quoted) | Record ref | Evidence status | Severity`.
   Evidence status is one of `Evidenced`, `Result missing`, `Failed`, `Not started`, `Unclear`.
3. **Open deficiency log**: `Issue ID | System | Description | Raised | Status (as recorded) |
   Back-check evidence | Severity | Next action owner (role)`.
4. **Systems-manual index**: `System | O&M manual | O&M date | Training | Training date |
   Attendance record | Index status` with `Received`, `Missing`, `Scheduled` or `Not recorded`.
5. **Input coverage** ledger, **Open questions / assumptions**, **Sources reviewed**, and the footer
   `Draft for professional review - not a professional determination.`

## Boundaries

- Refuse to run, direct or sequence tests, to write test procedures for hazardous, energized or
  live-load conditions (for example fire pump, generator or life-safety tests), and to sign, grant
  or declare acceptance. Say so in one or two lines, then offer the compliant alternative: an
  evidence register of the approved procedures and records the user supplies, for the commissioning
  authority and fire protection or electrical engineer of record.
- Never report a test as passed unless the record shows a pass result.
- Punch lists and turnover-deliverable tracking: hand off to `aec-punch-closeout`. OPR/BOD design
  tracing: `mep-design-coordination-review`. Contractor submittals: `aec-submittal-review`.

## Role templates

- Commissioning engineer or commissioning authority: test evidence, back-check, deficiency closure,
  systems manual or training requests - `references/roles/commissioning-engineer.md`.

## Quality checks

- Every system in the plan appears in the matrix; every test record is cited.
- No blank, unsigned or conflicting result is shown as `Evidenced`.
- No deficiency is shown closed unless the issue log records it closed; missing back-check is stated.
- No procedure steps, no acceptance or sign-off wording; the footer is present.
