# Dashboard item model

How the civil project dashboard turns the user's own mail, meetings, chats,
files and tasks into items. Apply these rules on every build and refresh so
IDs, sections and counts stay stable.

## Item record

Every item, whatever its source, carries these fields:

| Field | Rule |
| --- | --- |
| id | Stable ID: `{project code}-{type letter}-{short hash of first source ID}`. Never renumber on refresh. |
| project | Project code from the confirmed project list, or `Unassigned`. |
| section | One of the firm profile's `dashboard.sections`. |
| type | `Action`, `Waiting`, `Decision`, `Date`, `Pipeline` or `Meeting`. |
| summary | One line, plain words, under 120 characters. No mail body text. |
| owner | Who owes it, as written in the source (role or name). `User` for the signed-in user. |
| due | Date stated in the source, in the profile's `date_format`, or `Not stated`. |
| decision_date / decided_by | Decisions only. From the source, or `Not stated`. |
| status | `Open`, `In progress`, `Answered - pending review`, `Closed`, `Void` (output conventions vocabulary). |
| first_seen / last_activity | Timestamps of the earliest and latest source on the item. |
| sources | List of links: message, meeting, chat message, file or task URL, each with a label (`Mail 2026-11-10 from Client PM`). |
| flags | Any of: `Overdue`, `No reply 5+ business days`, `Decider not stated`, `Second-hand`, `Multi-project`, `New activity since completion`. |
| completed_date / evidence | Set only by the user in the app. |

Type letters: A Action, W Waiting, D Decision, T Date, P Pipeline, M Meeting.

## Classification signals by source

Use the strongest signal; when two types fit, create both items and link
them (for example, a mail that records a decision and assigns the user a
follow-up yields a Decision and an Action).

**Outlook mail**
- Action: the user is asked to do something ("can you send", "please
  revise", "need your stamp-ready set by"), or the user promised something
  in a sent message ("I'll get you the hydrology by Friday").
- Waiting: the user asked someone for something and the latest message in
  the thread is still the user's, or the other party promised a date.
- Decision: explicit decision language with a subject ("client approved
  option B for the detention basin", "agency accepted the deviation").
- Date: submittal deadlines, hearing dates, bid dates, comment due dates.
- Pipeline (consultant): RFP or RFQ notices, go / no-go discussions,
  proposal due dates, fee negotiations. Pipeline (owner): capital request
  gates, consultant proposals received, site options under evaluation.

**Outlook calendar**
- Meeting items for the window, with project match by title, attendees'
  organizations and location. Agency hearings and pre-application meetings
  are also Date items.
- A meeting with no agenda or notes yields a Meeting item only; do not
  invent outcomes.

**Teams chats and channels**
- Same signals as mail. Treat a message that quotes someone else as
  `Second-hand` unless the original is also found.
- Meeting chat or recap text that states decisions or action owners may
  be used; cite the recap message, not the recording.

**OneDrive and SharePoint files**
- Files shared with the user with a request in the share note become
  Actions. New versions of key deliverables (plan sets, reports, comment
  letters) become Date or Waiting items only when a related message gives
  a due date or request. Do not read file contents beyond the title,
  share note and first page unless the user asks.

**Planner and To Do tasks**
- Tasks assigned to the user become Actions with the task's own due date
  and status. Never change the task. If the task is complete in Planner or
  To Do, show it as `Closed` with the task link as evidence, but leave it
  in its section until the user archives it in the app.

## De-duplication

1. Same source object (same message ID, meeting ID, chat message ID, task
   ID) is one item.
2. Same thread or meeting series and same obligation (same owner, same
   deliverable noun, due dates within three days) is one item. Keep the
   earliest source as the ID anchor and add the others to `sources`.
3. A Planner or To Do task created from a mail ("flagged mail" or "create
   task") merges with the mail item.
4. When merged sources disagree on a due date or owner, show the latest
   stated value and add a note listing the other values with their
   sources. Never average or pick silently.
5. Never merge across projects. A multi-project item appears under each
   project with the same ID and a `Multi-project` flag.

## Aging and flags

- `Overdue`: due date before today and status not `Closed` or `Void`.
- `No reply 5+ business days`: Waiting items whose last activity is five
  or more business days old. Business days exclude weekends; holidays are
  excluded only if the user supplied a holiday calendar.
- `Decider not stated`: a Decision whose source does not say who decided.
  Keep it, flagged; do not guess the decider from the sender.
- `New activity since completion`: an archived item whose thread, meeting
  series or task shows activity after the completed date.

## Privacy and scope rules

- Read only the signed-in user's own content. Shared mailboxes, other
  people's calendars and channels the user is not in are out of scope.
- People appear only as the owner or decider of a specific item, exactly
  as named in the source. No per-person counts, response-time statistics,
  rankings or "who is slow" views.
- Summaries paraphrase. Do not copy mail bodies, attachments, phone
  numbers or signatures into the app or workbook.
- Fee, pricing and bid figures stay out of the dashboard unless the item
  is the user's own proposal; even then show "fee due" rather than amounts
  unless the user asks.

## Sections mapping

Map types to the profile's `dashboard.sections` by name, in the profile's
order:

| Type | Default section | OWNER profile section (if present) |
| --- | --- | --- |
| Meeting, items due today | Today | Today |
| Pipeline | Pipeline and proposals | Capital projects and CAR gates |
| Date (agency, permit, hearing) | Decisions and dates | Agency and permit milestones |
| Waiting (deliverable from consultant) | Waiting on others | Consultant deliverables due |
| Action | Action items | Action items |
| Decision | Decisions and dates | Decisions and dates |
| Waiting (other) | Waiting on others | Waiting on others |
| Completed by user | Archive | Archive |

An item due today appears in Today and in its home section; it counts
once in totals (its home section).
