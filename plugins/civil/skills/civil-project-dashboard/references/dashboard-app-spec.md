# Dashboard app spec

Build the dashboard as one self-contained HTML file per
`references/cowork-app-conventions.md`. This spec adds what is specific to
the civil project dashboard.

## Header

- App name `Project dashboard`, the user's display name, the profile name.
- `As of` timestamp of the data pull and the window read (for example
  `Mail and Teams 2026-10-28 to 2026-11-11; calendar to 2026-11-25`).
- Counts per section and a count of `Could not read` entries.
- Buttons: Export state (JSON), Import state, Export CSV, Print.

## Body layout

- **Left rail**: project list with open item counts; `All projects` and
  `Unassigned` at top. Selecting a project filters every section.
- **Main area**: one collapsible panel per `dashboard.sections` entry, in
  the profile's order. Each panel is a sortable, filterable table with a
  count in its heading.
- **Detail drawer** (opens on row click): summary, owner, due, type,
  flags, every source link with its label, first seen and last activity,
  user note (free text), status selector, Complete button.

Default columns per panel:

| Panel | Columns |
| --- | --- |
| Today | Time or due, project, type, summary, source |
| Pipeline and proposals | Project or pursuit, item, next date, owner, status, source |
| Action items | ID, project, summary, due, status, flags, source |
| Decisions and dates | ID, project, decision or date, decision date, decided by, source |
| Waiting on others | ID, project, what is owed, owed by, requested, days waiting, source |
| Archive | ID, project, summary, completed date, evidence, new activity flag |

OWNER profiles add the panels their `dashboard.sections` lists (for
example *Capital projects and CAR gates*, *Agency and permit milestones*,
*Consultant deliverables due*) with the same column pattern as the closest
default panel.

## Visual rules

- Overdue rows carry a text badge `Overdue` plus a left border; never rely
  on color alone.
- Flags render as short text chips (`No reply 5+ days`, `Decider not
  stated`, `Second-hand`, `New activity since completion`).
- Source links open the original message, meeting, chat message, file or
  task in a new tab. If only a reference is available (no URL), show the
  reference text, for example `Mail 2026-11-04 "RE: Basin option B"`.

## Completion and archive

- **Complete** is a user click. It asks for an optional evidence link or
  note (default: the item's latest source link), stamps `completed_date`
  with today's date and moves the item to Archive.
- Archive is never deleted. Each archived row keeps its sources, the
  completion date, the evidence and the user note. An **Undo** button
  returns an item to its previous section and clears the completion date.
- Archive has a **Verify** filter: items with `New activity since
  completion`, and items completed without an evidence link.
- Status changes and notes do not leave the browser. The app never calls
  mail, Teams, Planner or To Do.

## State storage

- Store user state in `localStorage` under the key
  `civil-dashboard::{file name}`. State per item: `id`, `status`,
  `completed_date`, `evidence`, `note`, `section_override`.
- On load, merge state onto the embedded data by `id`. Items in state but
  missing from the new data stay in Archive (if completed) or appear under
  a `No longer found in sources` filter (if open), never silently dropped.
- **Export state** writes a JSON file
  `{file name}_state_{YYYY-MM-DD}.json` with the shape
  `{ "app": "civil-project-dashboard", "as_of": ..., "items": [ ... ] }`.
  **Import state** reads
  the same shape and reports how many items were matched, new and
  unmatched.
- **Export CSV** writes the current filtered view with the visible columns
  plus `id` and `sources`.

## Print

Print stylesheet: hide the left rail and buttons, print each section as a
table with its heading and count, include the as-of line and the footer.

## Footer

`Personal organizing aid built from your own Microsoft 365 content - not
the project record. Draft for professional review - not a professional
determination.`

## Refresh task

When the user accepts a scheduled refresh, create a recurring Cowork task
at the profile's `dashboard.refresh_time` on working days with this
prompt (fill the bracketed values from the current build):

```
Refresh my civil project dashboard using the civil-project-dashboard
skill. Projects: [codes and keywords]. Sources: my own Outlook mail,
calendar, Teams, OneDrive and SharePoint files, and Planner or To Do
tasks. Window: since the last as-of time minus one day. Carry forward
state from [state JSON path or the existing dashboard file]. Overwrite
[file name].html in [folder]. Summarize what changed since the last
refresh. Do not send mail, post in Teams or change any task.
```

If scheduling is not available in this surface, give the user the same
prompt to run each morning and remind them to click Export state before
the rerun so completions carry forward.

## Hand-over checks

1. Section counts in the header equal the rows in each panel and the
   Excel workbook.
2. Every row has a source link or reference.
3. Opening the file offline shows no errors and makes no network calls.
4. Previously archived items from imported state are still in Archive.
