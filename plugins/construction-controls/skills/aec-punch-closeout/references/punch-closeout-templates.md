# Punch and closeout templates and checklist

## Checklist (every punch log and closeout tracker must pass)

Punch log
- [ ] One deficiency per row, with a specific location and element.
- [ ] Every source item is either a row or listed in a merged row's notes.
      Count in = count out + merged.
- [ ] Responsible trade is assigned with a reason, or `TBD - [A] or [B]` with
      an open question.
- [ ] Possible duplicates are marked, not silently dropped.
- [ ] Severity uses the output conventions' scale; occupancy, testing,
      turnover, life-safety and regulatory or GMP blockers are Critical.
- [ ] Status uses the standard vocabulary. `Closed` only with a cited
      verification. Reported-fixed items are `Answered - pending review`.
- [ ] IDs follow `numbering.punch_item`; existing IDs are preserved.
- [ ] No language implying acceptance of the work or code compliance.

Closeout tracker
- [ ] Each contract requirement cites the section and paragraph it came
      from.
- [ ] Profile-list items not found in the documents are marked
      `Profile list - confirm contract requirement`.
- [ ] Deliverables are expanded per section or system where required.
- [ ] Status is cited to the submittal log or received documents, or `Open`.
- [ ] Blocking punch items are linked.

Both
- [ ] Open questions / assumptions, Sources reviewed and footer present.

## Merge rules for de-duplication

| Situation | Action |
| --- | --- |
| Same location, same element, same deficiency, different walks | Merge; keep earliest date identified; list all sources |
| Same location and element, different deficiency | Keep separate |
| Same deficiency type, different rooms | Keep separate (one row per location) |
| Vague location ("corridor") vs specific ("Corridor 210, grid C/4") | Possible duplicate; keep both, flag, ask the walker |
| Item marked fixed on a later walk | Update status to `Answered - pending review` unless the walk records verification |

## Punch log template

| Punch ID | Area | Room / location | Element | Deficiency | Discipline | Responsible trade | Severity | Status | Date identified | Identified by (role) | Target date | Merged IDs / notes | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [per pattern] | Level 2 | Room 214 | Door 214A hardware | Closer not adjusted; door does not latch | A | Door hardware installer | 2 Major | Open | YYYY-MM-DD | Architect | TBD | Merged: [ID] | [Walk notes, p. 3, item 12] |

## Punch summary by trade

| Responsible trade | Open | Answered - pending review | Closed | Critical items | Total |
| --- | --- | --- | --- | --- | --- |

## Closeout tracker template

| ID | Deliverable | Spec section / system | Requirement detail (copies, format, timing) | Responsible party | Reviewer | Required by | Status | Date received | Basis | Blocking punch IDs | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CL-1 | [deliverable] | [section as cited] | [as stated] | [role/company] | [role] | [milestone or date as stated] | Open | - | Contract | - | [Doc, section, paragraph] |
| CL-2 | [deliverable] | - | Not stated in the documents provided. | TBD | TBD | TBD | Open | - | Profile list - confirm contract requirement | - | Firm profile, closeout list |

## Deliverable categories to look for in the closeout sections

Use as a search prompt, not as requirements. Record only what the documents
state, plus profile-list items marked as such.

- Administrative: notice of substantial completion request, contractor's
  punch list, final payment application, final lien or claim releases,
  consent of surety, final change order reconciliation, insurance changeover.
- Record documents: as-built or record drawings, record specifications,
  record product data, survey or field records, digital models if required.
- Operation and maintenance: O&M manuals per system or section, spare parts
  lists, maintenance schedules, emergency procedures.
- Warranties and guarantees: per section, with start dates and durations as
  stated, special or extended warranties, manufacturer and installer
  warranties.
- Attic stock and spare parts: items and quantities as stated, delivery
  location, receipt sign-off.
- Training and demonstration: sessions per system, durations, audiences,
  agendas, sign-in sheets, recorded sessions if required.
- Testing, commissioning and certificates: test and balance reports,
  commissioning reports and issues logs, inspection certificates, equipment
  start-up reports, permits and approvals by the AHJ, certificate of
  occupancy (issued by the AHJ, not by the project team).
- Final cleaning, keys and access devices, removal of temporary facilities,
  and site restoration.

## Owner and regulated-facility additions

When the firm profile perspective is owner, or the profile's closeout list
includes them, add tracker rows per system for items such as:

- Turnover package per system, with system boundary drawings and an index.
- Factory and site acceptance test reports.
- Installation and operational qualification execution support and executed
  protocols, noting which party executes them per the profile.
- Cleanroom or controlled-environment test reports (filter integrity,
  airflow, room classification) where the profile lists them.
- Instrument calibration certificates.
- Record P&IDs and as-built drawings.

Flag punch items in classified areas or on direct-impact or qualified systems
for Quality review. Do not decide whether an item affects the validated
state.

## Summary block template

```
Punch log: [n] items received from [n] sources; [n] after de-duplication
([n] merged, [n] possible duplicates flagged).
By severity: Critical [n] / Major [n] / Minor [n] / Observation [n].
By status: Open [n] / Answered - pending review [n] / Closed [n].
Closeout: [n] deliverables tracked ([n] contract, [n] profile list);
[n] outstanding; top blockers: [IDs].
Action needed: [who does what next].
```
