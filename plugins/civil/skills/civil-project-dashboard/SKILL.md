---
name: civil-project-dashboard
description: Builds and refreshes a personal civil project dashboard from the signed-in user's own Outlook mail, calendar, Teams chats and channels, OneDrive and SharePoint files, and Planner or To Do tasks. Consolidates pipeline and proposal items, action items, recorded decisions with dates and who decided, upcoming meetings and waiting-on-others items into one self-contained HTML app where every item links to its source, plus an Excel tracker. Completed items move to an archive with the completion date and evidence link for later verification, and a recurring morning refresh can be scheduled. Use for "build my project dashboard", "morning project roundup", "what did we decide on this project and when", "what am I waiting on", "refresh my dashboard", "archive what I finished". Do NOT use for hours or timesheet entries - use civil-timesheet-tracker; for staffing or utilization forecasts - use civil-utilization-planner; for permit or jurisdiction research - use civil-ahj-screening.
license: MIT
metadata:
  version: "1.0.0"
  author: Civil Engineering for Cowork
  category: civil-engineering
---

# Civil project dashboard

## Purpose

Give the engineer one place to start the day: what is due, what was decided,
what is in the pipeline and who owes them what, pulled from their own
Microsoft 365 content and linked back to the source. The dashboard is a
personal organizing aid. It never acts for the user, never reports on anyone
else's activity and never replaces the project's official record (contract,
meeting minutes, document control).

## Before you start

1. Read `references/firm-profile.md` (perspective, `dashboard.sources`,
   `dashboard.sections`, `dashboard.archive_rule`, `dashboard.refresh_time`,
   `projects` if present, `numbering.file_name`),
   `references/professional-guardrails.md` (especially "Time and activity
   data is the user's own"), `references/output-conventions.md` and
   `references/cowork-app-conventions.md`.
2. Read `references/dashboard-item-model.md` (item types, classification
   signals, de-duplication and stable IDs) and
   `references/dashboard-app-spec.md` (layout, archive behavior, state
   export and the refresh prompt).
3. Establish the **project list**. Use, in this order: projects the user
   names; the firm profile's `projects` list; project numbers and names
   that recur in the user's mail subjects, meeting titles and Teams channel
   names. Confirm an inferred list with the user before the first build.
   Each project needs a code, a name and two to five match keywords
   (client, site, agency, project number pattern).
4. Establish the **window**. First build: mail, chats and tasks from the
   last 14 days and calendar for the next 14 days. Refresh: from the
   previous "as of" time minus one day of overlap. Use the user's window if
   they give one.
5. Check for **prior state**. If the user supplies an exported state JSON
   or the existing dashboard file, load it so completed and archived items,
   notes and manual edits carry forward.
6. Note the **perspective**. Consultant (default): pipeline means proposals
   and pursuits, waiting-on-others means clients, agencies and
   subconsultants. OWNER (for example the Caldova profile): use the
   profile's sections (capital projects and CAR gates, agency and permit
   milestones, consultant deliverables due) and treat consultants and
   contractors as the parties you wait on.

## Steps

1. **Pull only the user's own content** from each source in
   `dashboard.sources`: mail they sent or received, their calendar, chats
   and channels they are a member of, files they own or that were shared
   with them, and tasks assigned to them. Do not open other people's
   mailboxes, calendars or task lists, even if access exists.
2. **Match each signal to a project** using the project keywords. Signals
   that match no project go to an "Unassigned" group, not into the trash.
   If a signal matches two projects, keep it under both and say so.
3. **Classify** each signal into an item type with the rules in
   `references/dashboard-item-model.md`: Action item (the user owes it),
   Waiting on others (someone owes the user), Decision, Date or milestone,
   Pipeline or proposal item, Meeting. A single message can produce
   several items.
4. **Extract fields**: short summary in the user's terms, owner (role or
   name as written in the source), due date if stated, decision date and
   who decided, and the source link (message, meeting, chat message, file
   or task URL). Write `Not stated` for a missing due date; never invent
   one.
5. **Record decisions only when the source states them** ("we agreed",
   "approved to proceed with option B", "client selected", "agency
   confirmed"). Capture the decision text, decision date (when it was
   made, not when it was mailed, if both are stated), who decided and the
   source. A proposal or a question is not a decision.
6. **De-duplicate** across sources with the rules in the item model: one
   item per real-world obligation, with every source link kept on the
   item. Give each item a stable ID derived from its first source so user
   state survives regeneration.
7. **Age and flag**: overdue items, waiting-on items with no reply after
   five business days, decisions with no recorded decider, and items
   whose source is a forwarded or second-hand message.
8. **Respect completion state**. Items the user completed in a previous
   version stay in Archive with their completion date and evidence link,
   per `dashboard.archive_rule`. If new activity appears on an archived
   item after its completion date, show it in Archive with a "New activity
   since completion - verify" flag; do not move it back on your own.
9. **Build the app** per `references/dashboard-app-spec.md` and the
   Excel tracker, then run the hand-over checks below.
10. **Offer the refresh.** Offer a recurring Cowork task at
    `dashboard.refresh_time` that regenerates the same file name from the
    same sources and carries forward exported state. If scheduling is not
    available in this surface, give the exact rerun prompt from
    `references/dashboard-app-spec.md`.

What the skill never does: send, reply to or forward mail; post in Teams;
accept or decline meetings; mark Planner or To Do tasks complete; change
file permissions. Completing an item is a user action in the app only.

## Outputs

Produce, following `references/output-conventions.md`:

1. **Chat summary** - as-of time, sources read, item counts by section,
   the top five items for today (overdue first), and new decisions since
   the last refresh.
2. **Dashboard app** - one self-contained HTML file named per
   `numbering.file_name` (artifact `Dashboard`), with the sections in
   `dashboard.sections` in that order, each item linked to its source,
   completion moving items to Archive, and Export / Import state JSON.
3. **Excel tracker** with sheets:
   - *Items* - ID, section, project, type, summary, owner, due date,
     status, first seen, last activity, source(s).
   - *Decisions* - ID, project, decision, decision date, decided by,
     recorded in, source, confidence.
   - *Waiting on others* - ID, project, what is owed, owed by, requested
     date, days waiting, last follow-up, source.
   - *Archive* - ID, project, summary, completed date, completed by
     (`User`), evidence link, new activity flag.
   - *Could not read* - source, item, reason.
4. *Open questions / assumptions*, *Sources reviewed* (source type, window,
   count read), footer. The app footer also says the dashboard is a
   personal organizing aid, not the project record.

## Quality bar

Before answering, check:

- Every item has a working source link or a clear source reference. No
  source, no item.
- Only the signed-in user's own content was read. No view of a
  colleague's activity, workload or responsiveness.
- No invented due dates, decision dates, deciders or project numbers.
- Duplicates merged; section counts in the summary match the app and the
  workbook.
- Archived items were archived by the user, never by the skill; nothing
  was deleted.
- Mail bodies are summarized, not embedded.

## Example prompts

- "Build my project dashboard from the last two weeks of mail, Teams and
  my calendar, and refresh it every morning at seven."
- "Refresh my dashboard and tell me what changed since yesterday."
- "What decisions were made on the WCD1 site selection and who made them?"
- "Show me everything I'm waiting on from consultants, oldest first."
