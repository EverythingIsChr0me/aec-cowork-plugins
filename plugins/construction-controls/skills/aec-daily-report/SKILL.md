---
name: aec-daily-report
description: Turns raw field notes, voice-note transcripts, photo captions or superintendent texts into a structured construction daily report - weather as reported, manpower by trade and company, equipment, work performed by area, deliveries, inspections, visitors, delays and causes, safety observations and incidents, and open issues. Flags items that may need an RFI, a change notice or an incident report and names the skill to use, without drafting them. Use for "write up today's daily report", "turn my field notes into a daily", "daily log from this voice memo", "superintendent's report for yesterday", "owner's rep daily observation". Do NOT use for meeting notes or OAC minutes - use aec-meeting-minutes; for drafting the RFI itself - use aec-rfi-assistant; for pricing a change - use aec-change-order-analysis; for a hazard analysis or toolbox talk - use aec-safety-jha; for punch lists - use aec-punch-closeout.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: construction
---

# Daily report

## Purpose

Turn what the field actually recorded today into a complete, factual daily
report that a project manager, owner or claims reviewer can rely on later,
with every entry traced to the note it came from and nothing filled in by
guesswork.

## Before you start

1. Read `references/firm-profile.md` for perspective, numbering
   (`numbering.daily_report`), disciplines, safety settings and glossary. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/daily-report-template.md`.
3. Decide the perspective from the firm profile and the notes:
   - **Contractor** - the superintendent's or foreman's record of own and
     subcontractor work.
   - **Owner or owner's representative** - an observation report of what was
     seen, not a record of the contractor's means and methods.
   **If the firm profile says you are the owner**, title the report "Owner's
   representative daily observation report", record contractor manpower and
   activities as *observed* or *as reported by [role]*, keep owner-specific
   items (GMP area access, gowning, work permits, Quality or C&Q witness
   points, change control references) in their own rows, and never direct the
   contractor's means and methods in the report.
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - project name or number, and the report date
   - the field notes, transcript, photo captions or messages for that date
   - the author's role (superintendent, foreman, owner's rep, inspector)
   - optionally: the previous daily report (to carry forward open issues),
     the look-ahead schedule, the RFI log, and any delivery or inspection logs

## Steps

1. **Fix the date and scope.** Confirm the report date and shift. If the
   notes span more than one day, split them and produce one report per date.
   Number each report with the firm profile's `numbering.daily_report`
   pattern, or `TBD` if the project number is unknown.
2. **Record weather exactly as reported.** Use only conditions, temperatures,
   precipitation and times stated in the notes. Never invent or look up
   weather. If none is given, write `Not recorded in field notes` and add an
   open question. Note any weather the notes say affected work.
3. **Build the manpower table** by company and trade, with headcount and
   hours only where stated. Do not add up a total from partial counts without
   saying it is partial. Never list workers by name; use roles and companies.
4. **List equipment** on site, with status (working, idle, down) where stated.
5. **Write work performed by area.** Group by building, level, grid or room,
   and by discipline code from the firm profile. One line per activity, past
   tense, factual. Quantities and percent complete only where the notes give
   them.
6. **Capture deliveries, inspections and tests, and visitors.** For
   inspections and tests, record who inspected, what, and the stated result.
   Write the result as given (for example, "inspector noted no corrections" or
   "re-inspection required"). Never record a pass, approval or acceptance that
   the notes do not state.
7. **Record delays and their causes** as described: what was delayed, how
   long, the stated cause, and who reported it. Do not assign fault or
   entitlement. If a delay could affect contract time, flag it for review.
8. **Record safety observations and incidents.** Separate positive
   observations, hazards observed, near misses and incidents. Refer to people
   by role only and omit medical details beyond what the report needs. If a
   note describes an imminent-danger condition (for example, an unprotected
   edge, an energized conductor, an unsupported trench), put a
   `STOP-WORK CONCERN` line at the top of the report and state what was
   reported and whether the notes say it was corrected. Add: "This report
   supports, and does not replace, the competent person and the site safety
   plan."
9. **List open issues** carried forward from the previous report and new ones
   from today, each with an owner role and status from the output
   conventions' status vocabulary.
10. **Flag follow-ups for sibling skills.** Review every entry and flag, but
    do not draft:
    - `Possible RFI` - a conflict, missing information or unclear document
      -> aec-rfi-assistant
    - `Possible change notice` - extra work, directed work, differing
      conditions, owner-caused delay -> aec-change-order-analysis
    - `Incident report needed` - injury, property damage, near miss or
      environmental release -> the site's incident reporting process
    - `JHA review` - new or changed task, or a hazard without controls
      -> aec-safety-jha
    - `Punch / deficiency` - incomplete or defective installed work
      -> aec-punch-closeout
    Each flag cites the note it came from. A flag is not a claim or notice;
    remind the user to give any notice the contract requires within its
    stated time.

## Outputs

Produce, in this order, following `references/output-conventions.md` and the
layout in `references/daily-report-template.md`:

1. **Header** - report no., project, date, shift, author role, report type
   (contractor daily or owner's observation).
2. **Summary** - three to six lines: key work, headcount if stated, delays,
   safety status, and actions needed.
3. **Weather** - table with columns: time, conditions, temperature,
   precipitation, wind, impact on work, source.
4. **Manpower** - table with columns: ID, company, trade, discipline,
   headcount, hours, area, source.
5. **Equipment** - table with columns: ID, equipment, company, status, hours,
   area, source.
6. **Work performed** - table with columns: ID, area, discipline, activity,
   quantity / progress, company, source.
7. **Deliveries** - table with columns: ID, time, supplier, material,
   quantity, received by (role), condition / notes, source.
8. **Inspections and tests** - table with columns: ID, time, inspector
   (agency or role), item inspected, result as stated, follow-up, source.
9. **Visitors** - table with columns: ID, time, organization, role, purpose,
   source.
10. **Delays and impacts** - table with columns: ID, activity affected,
    duration, cause as reported, reported by, possible time impact (Possible /
    Not expected / Unknown), source.
11. **Safety** - table with columns: ID, type (observation, hazard, near
    miss, incident), description, area, action taken, status, source.
12. **Open issues** - table with columns: ID, issue, owner (role), date
    raised, status, source.
13. **Follow-up flags** - table with columns: ID, flag, entry ref, reason,
    suggested skill or process, source.
14. **Open questions / assumptions**, **Sources reviewed**, and the footer.

Omit an empty section only by writing `None reported.` under its heading; do
not delete the heading. If the user asks for a file, produce a Word document
named with the firm profile's `numbering.file_name` pattern.

## Quality bar

Before you answer, check the report against the checklist in
`references/daily-report-template.md`. Fix anything that fails. A daily report
that states weather the notes did not give, records a pass the inspector did
not state, assigns blame for a delay, or names an injured worker is not
ready.

## Example prompts

- "Here are my notes and a voice memo transcript from today on Level 3. Write
  the daily report."
- "Turn these photo captions from the site walk into an owner's rep daily
  observation report for 2026-11-10."
- "Write yesterday's daily from these texts and carry forward the open issues
  from the attached report."

## Role templates

- Construction inspector - the request says inspector, construction or special inspection, or inspection log, or the notes record what the author inspected, measured or tested: read `references/roles/construction-inspector.md` and add its inspection evidence and non-conformance tables.
- Resident engineer - the request says resident engineer, RE, owner's engineer or owner's field observation, or asks about contractor compliance, pay item quantities or RFI and NCR candidates: read `references/roles/resident-engineer.md` and add its compliance, quantity and candidate tables.
- If neither signal is present, use the base report. If both apply, use both files and keep each table once.
