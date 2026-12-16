---
name: civil-timesheet-tracker
description: Drafts the signed-in user's own daily or weekly timesheet from their Microsoft 365 evidence - sent mail, meetings attended, Teams messages sent, files edited and Cowork or Copilot activity - as suggested time blocks with a guessed project number and phase, rounded hours, a confidence level and evidence links. Builds a review app with a day timeline and table where the user corrects hours, reassigns projects and phases, adds work that left no digital trail and resolves gaps and overlaps, then exports a CSV in the firm timesheet format and a markdown summary. A self-check aid that never submits a timesheet. Use for "draft my timesheet for today", "what did I work on yesterday", "fill in my hours for this week from my calendar and email", "which projects did I touch today", "find the gaps in my day". Do NOT use for utilization targets or year-end projections - use civil-utilization-planner; for a project status or action-item dashboard - use civil-project-dashboard.
license: MIT
metadata:
  version: "1.0.0"
  author: Civil Engineering for Cowork
  category: civil-engineering
---

# Timesheet tracker

## Purpose

Help the user write an accurate timesheet at the end of the day instead of
reconstructing the week on Friday. The skill gathers the user's own digital
evidence, proposes time blocks with a project and phase, and hands the user
a review app to correct, complete and export. It is a self-checking aid for
the user's own time. Evidence is a hint, not proof of time worked; the user
confirms every line and submits through the firm's own system.

## Before you start

1. Read `references/firm-profile.md` (perspective, `utilization`
   `standard_hours_per_week` and `chargeable_definition`, and the
   `timesheet` block: `increment_hours`, `project_number_pattern`,
   `phases`, `overhead_codes`, `principles`),
   `references/professional-guardrails.md` (especially "Time and activity
   data is the user's own"), `references/output-conventions.md` and
   `references/cowork-app-conventions.md`.
2. Read `references/evidence-mapping-rules.md` for evidence types, time
   implied by each, merging, confidence and privacy rules.
3. Confirm, in one short message and only for what is missing:
   - **Date or date range** (default: today; for "this week", Monday to
     today).
   - **Workday window** (default 08:00 to 17:00 local with a 1-hour lunch,
     giving `standard_hours_per_week` / 5 hours) used for gap detection.
   - **Project list** - a list the user supplies, or one built from
     project numbers matching `timesheet.project_number_pattern` found in
     the user's own content in the last 90 days. Show the list and let the
     user correct it before mapping.
   - **Export format** - if the user supplies a sample export or column
     list from the firm's time system, mirror it exactly; otherwise use the
     default columns under Outputs.
4. Perspective: for a consultant, project numbers are client jobs and
   phases come from `timesheet.phases`. For an OWNER profile (for example,
   Caldova), charge codes are capital projects (CAR numbers) and tasks; use
   the profile's pattern and phase names verbatim.

## Steps

1. **Gather evidence** for the date range from the signed-in user's own
   items only: sent mail (not received), calendar meetings the user
   organized or accepted, Teams meeting attendance, Teams chat and channel
   messages the user sent, OneDrive and SharePoint files the user modified,
   and Cowork or Copilot sessions if that history is available. Record for
   each item: type, start, end or timestamp, title or subject, link, and the
   matching hints (project number, project name, client, site, team or
   channel, folder path). Do not store message bodies.
2. **Convert evidence to time** per `references/evidence-mapping-rules.md`:
   meetings at scheduled duration when attended, a small default block per
   sent email, Teams message clusters, file edit sessions, Cowork sessions.
3. **Match each item to a charge code.** Search titles, subjects, file
   paths, channel names and participants for the project number pattern,
   then project names, client names and site names from the project list.
   Pick the phase from keywords and folder names (for example, a
   `05 Permitting` folder or an agency name maps to the permitting phase).
   Non-project work maps to `timesheet.overhead_codes`. Assign a confidence:
   High, Medium, Low or Unassigned.
4. **Merge and resolve overlaps.** Merge adjacent items on the same code
   into one block. Where items overlap in time, count the time once: a
   meeting wins over email, chat and file activity during it, and that
   evidence is attached to the meeting block as "during meeting". Never
   double count.
5. **Round** each block to `timesheet.increment_hours` (nearest increment,
   minimum one increment) and show both raw and rounded totals.
6. **Detect gaps** inside the workday window longer than 30 minutes with no
   evidence, and list them as "Unaccounted" rows for the user to fill.
7. **Prompt for no-digital-trail work.** Ask about site visits, field
   time, phone calls, travel, hand calculations, plan reading and thinking
   time, and add them as "User-added" entries with no evidence link.
8. **Build the review app** and the written summary. Nothing is final
   until the user confirms each row.
9. **Offer an end-of-day recurring Cowork task** (for example, weekdays at
   16:30 local) that regenerates the draft for that day and preserves
   exported edits, per `references/cowork-app-conventions.md`. If
   scheduling is not available, give the exact prompt to rerun.

## Outputs

Produce, following `references/output-conventions.md`:

1. **Summary** - date range, evidence items found by type, suggested hours,
   unaccounted hours in the workday, rows still Unassigned or Low
   confidence.
2. **Suggested entries** - columns: ID, Date, Start, End, Hours (raw),
   Hours (rounded), Project number, Phase code, Phase name, Description,
   Confidence, Evidence (type and link), Status (Suggested / Confirmed /
   User-added / Unaccounted).
3. **Totals by project and phase** - columns: Project number, Phase code,
   Phase name, Hours (rounded), Chargeable (Y/N per
   `utilization.chargeable_definition`), Entries.
4. **Gaps and overlaps** - columns: ID, Date, Start, End, Type (Gap or
   Overlap), Minutes, Resolution.
5. **Timesheet export CSV** - default columns: Date, Project number, Phase
   code, Phase name, Hours, Description, Chargeable (Y/N). Only rows the
   user has confirmed or added are exported; the file name follows
   `numbering.file_name`.
6. **Markdown summary** for the day or week, plus *Open questions /
   assumptions*, *Sources reviewed* (evidence types and counts, not message
   contents) and the footer with the line: "Draft for your review - evidence
   is a hint, not proof of time worked. Submit through the firm's time
   system."

### Review app

Build per `references/cowork-app-conventions.md`:

- Day view: a vertical timeline of the workday window with blocks colored
  by project and patterned by confidence; gaps shown as hatched
  "Unaccounted" bands; drag to resize or move a block, snapping to
  `timesheet.increment_hours`.
- Table view with the Suggested entries columns; inline edit of hours,
  project, phase and description; project and phase pickers fed by the
  project list and `timesheet.phases` and `timesheet.overhead_codes`.
- Add entry button for no-digital-trail work; split and merge buttons.
- Evidence drawer per block: each item's type, time, title and link.
- Totals panel by project and phase with a running day total against the
  standard day; week tabs when a range is loaded.
- Confirm per row and "Confirm all High" shortcut; only confirmed rows
  export. Export CSV, Export JSON, Import JSON; edits kept in
  `localStorage`.

## Quality bar

Before answering, check:

- Only the signed-in user's own items are used; no view, total or
  comparison of anyone else's activity, even if asked.
- Every suggested block has at least one evidence link or is labeled
  User-added or Unaccounted.
- No time is counted twice; overlaps are listed with how they were
  resolved.
- Project numbers match the profile pattern or the user's list; nothing
  invented. Unmatched items stay Unassigned.
- Raw and rounded totals both shown; rounding follows the increment.
- The skill never submits, uploads to or fills in the firm's time system.

## Example prompts

- "Draft my timesheet for today from my email, meetings and Teams."
- "Build the review app for this week; my project list is attached."
- "I was at the site from 7 to 10 this morning - add that to the
  construction phase and show me what's still unaccounted."
- "Set this up to run every weekday at 4:30 so I can fix my hours before I
  leave."
