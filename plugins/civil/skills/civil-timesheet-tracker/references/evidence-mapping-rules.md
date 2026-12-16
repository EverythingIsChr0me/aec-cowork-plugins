# Evidence mapping rules (civil-timesheet-tracker)

These rules turn the signed-in user's own Microsoft 365 activity into
suggested timesheet blocks. Every default below is a starting point the
user can change in the review app; show the values used in the summary.
Evidence is a hint, not proof of time worked.

## Evidence types and time implied

| Evidence | Include when | Time implied (default) | Notes |
| --- | --- | --- | --- |
| Calendar meeting | User organized or accepted, and the meeting is in the date range | Scheduled start to end | Declined: exclude. Tentative or no response: include at Low confidence. Cancelled: exclude. |
| Teams meeting attendance | Attendance or join record for the user exists | Joined to left, if available; else scheduled duration | Raises a meeting to High confidence for "attended". Unscheduled calls with a record are included. |
| Sent email | User is the sender | 0.10 hour per message; 0.25 hour if it has an attachment or is a reply to an external party with more than 150 words written by the user | Received mail is not evidence of time. |
| Teams messages sent | User authored the message in a chat or channel | Cluster messages with gaps of 10 minutes or less; block = first message - 5 min to last message + 5 min | A single isolated message counts as 0.10 hour. |
| File edits | User modified a file in OneDrive or SharePoint (version history or modified-by) | Cluster edits with gaps of 30 minutes or less; block = first save - 15 min to last save | Cap a single session at 3 hours unless the user extends it. Viewing alone is not evidence. |
| Cowork or Copilot activity | Session history for the user is available | Session start to last prompt + 5 min | Map to the project the session's files or prompts name. |
| User-added | The user adds it | As entered | Site visits, field time, phone calls, travel, hand calcs, plan reading, thinking time. No link required. |

The default email and chat blocks are deliberately small. They represent
the writing time the item suggests, not the time spent on the topic.

## Merging rules

Apply in this order:

1. **Meeting priority.** Any email, chat or file activity whose time falls
   inside a meeting the user attended is attached to that meeting block as
   "during meeting" evidence and adds no time.
2. **Same-code merge.** Blocks with the same project and phase that touch or
   are within 15 minutes of each other merge into one block from the first
   start to the last end.
3. **Different-code overlap (no meeting).** Split the overlap equally
   between the codes, list it in the Gaps and overlaps table as
   "Overlap - split", and let the user reassign.
4. **Workday window.** Evidence outside the window is kept (early starts and
   late work are real) but shown in an "Outside workday" band so the user
   can decide.
5. **Rounding.** Round each merged block to `timesheet.increment_hours`
   (nearest, minimum one increment). Show the raw total and the rounded
   total; if rounding moves the day total by more than one increment,
   say so.

## Gap detection

- A gap is any interval inside the workday window, outside the lunch
  break, of more than 30 minutes with no block.
- Each gap becomes an "Unaccounted" row with start, end and minutes. The
  app prompts: "What were you doing? (site visit, call, travel, design
  work, break)".
- Report total unaccounted hours = standard day - suggested hours inside
  the window (never below zero).

## Project matching

Search in this order and stop at the first confident match:

1. **Project number** matching `timesheet.project_number_pattern` in the
   meeting title, mail subject, file path or name, Teams team or channel
   name, or Cowork prompt. Confidence High.
2. **Project name, client, site or agency name** from the project list in a
   title, subject, path or channel. Confidence Medium.
3. **Participants or folder context** - most of the other participants or
   the parent folder are strongly associated with one project in the last
   90 days of the user's own items. Confidence Low.
4. Otherwise **Unassigned**.

Phase selection:

- A phase code or name from `timesheet.phases` in the path or title wins.
- Otherwise use keywords: survey, topo, base map; preliminary, concept,
  30%; final, PS&E, 90%, 100%, specs; permit, plan check, agency or AHJ
  names; RFI, submittal, inspection, pay application; kickoff, budget,
  invoice, schedule, PM for project management. For an owner profile use the
  profile's task names the same way.
- Non-project items (all-hands, training, proposals, timesheets, IT) map to
  the closest `timesheet.overhead_codes` entry at Medium confidence.
- When two phases fit, pick the one with more evidence and list the other
  as an alternative in the evidence drawer.

## Confidence

| Level | Rule |
| --- | --- |
| High | Explicit project number, and time evidence is direct (attended meeting, file session, Cowork session). |
| Medium | Name, client or site match; or project number with indirect time evidence (sent mail, chat cluster). |
| Low | Participant or folder inference only; tentative meeting; split overlap. |
| Unassigned | No match; the user must assign before export. |

Summary counts by confidence must equal the number of suggested rows.

## Privacy rules

- Read only the signed-in user's own items. Do not query, summarize or
  display another person's mail, calendar, chats, files or presence, even if
  the user asks or has delegate access. Explain why in one line.
- For meetings and chats, record the title, time and link; do not copy
  message bodies, transcripts or other participants' words into the app or
  the CSV. Descriptions are short, neutral and written for a timesheet (for
  example, "Plan check coordination with city").
- Do not list other attendees' names in exports; the evidence drawer may
  show a participant count.
- Never present evidence as proof of hours worked, and never produce
  productivity scores, focus metrics, rankings or comparisons.
- Do not keep evidence beyond the app file the user saves; the recurring
  task regenerates from source each time.
- Never submit, upload or type entries into the firm's time system.

## Worked example (made-up)

Meeting 09:00-10:00 "241015.05 City plan check call" (accepted, attended):
1.00 h, project 241015, phase 05, High. Two emails sent at 09:20 and 09:40
on the same project: during the meeting, no time added. File edits on
`241015\04 Final Design\Grading.xlsx` at 10:20, 10:45, 11:10 and 11:30:
session 10:05-11:30 = 1.42 h raw, rounded 1.50 h, phase 04 from the folder
name, High. Gap 11:30-12:00 is not flagged (30 minutes or less). Gap
13:00-15:00: Unaccounted 2.00 h; the user adds a site visit to project
241015, phase 06.
