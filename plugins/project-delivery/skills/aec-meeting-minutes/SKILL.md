---
name: aec-meeting-minutes
description: Turns an OAC (owner-architect-contractor), progress, coordination or design meeting transcript or rough notes into formal construction meeting minutes. Uses old business / new business numbering that carries open items forward from the previous minutes, so a number such as 3.04 persists until the item closes. Separates decisions from discussion, attributes statements only to people the source shows making them, and produces an action-item log (ID, item, owner, due, status, source). Use for "write up the OAC minutes", "turn this Teams transcript into meeting minutes", "update last week's minutes with today's meeting", "carry forward the open items". Do NOT use for daily field reports, manpower or weather logs - use aec-daily-report; for drafting an RFI raised in the meeting - use aec-rfi-assistant; for evaluating a change discussed in the meeting - use aec-change-order-analysis; for project retrospectives - use aec-lessons-learned.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: construction
---

# Meeting minutes

## Purpose

Produce minutes that a project team can rely on as the record: every open
item carried forward under its original number, every decision clearly
separated from discussion, and every statement attributed only where the
source supports it.

## Before you start

1. Read `references/firm-profile.md` for perspective, `numbering.meeting`,
   date format, disciplines and glossary. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/carry-forward-rules.md` and
   `references/minutes-template.md`.
3. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - the transcript, recording summary or notes for this meeting
   - the previous minutes (search the supplied files and the user's
     Microsoft 365 content for the prior meeting of the same type and
     project)
   - the agenda and attendance list or meeting invitation, if available
   - project name or number, meeting type and meeting number
   If no previous minutes are found, ask once whether this is the first
   meeting of the series. If the user does not know, treat every item as new
   business and say so.

## Steps

1. **Identify the meeting.** Meeting number per `numbering.meeting`, type,
   date, time, location or online platform, and author role. Build the
   attendee list only from the attendance record, invitation responses or
   transcript participants. Mark anyone invited but not shown present as
   `Not confirmed present`.
2. **Load the open items.** From the previous minutes, list every item that
   is not `Closed` or `Void`, with its number, topic, owner, due date and
   last status. Items closed in the previous minutes are dropped.
3. **Update old business.** For each carried item, find the related
   discussion in the transcript or notes. Add a dated update line beneath the
   prior text, update status, owner and due date only where the source
   supports it, and cite the timestamp or page. If the item was not
   discussed, carry it forward with "No update recorded [date]". Never
   renumber an old item.
4. **Add new business.** Number new topics with the current meeting number
   and the next sequence, per the carry-forward rules. Group by the agenda
   headings if an agenda exists; otherwise follow the order of discussion.
5. **Classify every entry** as `Decision`, `Action`, `Information` or
   `Discussion - no decision`, using the tests in the carry-forward rules. A
   decision needs an explicit statement of agreement or direction in the
   source. If the group talked a topic through without a clear outcome,
   record it as discussion and add an open question.
6. **Attribute carefully.** Name a person only when a speaker label, the
   notes, or the attendance record ties the statement to that person. If the
   speaker is uncertain, write `[speaker unclear]` or attribute to the party
   (for example, "Contractor reported"). Paraphrase neutrally; quote only
   decisions or commitments where exact wording matters. Do not record tone,
   side conversations, personal remarks or anything said to be off the record.
7. **Build the action-item log.** One row per action. Owner only if
   assigned or accepted in the source; otherwise `TBD - confirm`. Due date
   only if stated; convert relative dates (for example, "by next meeting")
   using a stated date and note the conversion. Use the status vocabulary in
   output-conventions. Do not mark an item `Closed` unless the source shows
   it was completed or the attendees agreed to close it.
8. **Cross-reference project records.** Keep RFI, submittal, PCO, change
   order and drawing numbers exactly as stated. Where an item needs another
   skill (for example, a new RFI or a change evaluation), note it in one line.
9. **Close the minutes** with the next meeting date if stated, and the
   corrections line from the template.

## If the firm profile says you are the owner

- Add a **decisions needed from the owner** list: items waiting on owner
  approval, funding or direction, with the date the source says they are
  needed.
- Flag items that may affect a GMP (good manufacturing practice) area,
  direct-impact system, qualified utility, room classification, or
  commissioning and qualification (C&Q) milestones, and mark them
  "Quality review required". Never record a GMP impact decision as made
  unless the source shows the Quality representative stating it.
- Flag decisions that may need capital governance approval under the
  profile's `capital_governance` thresholds, without stating the outcome.
- Reference a change control record number only if the source gives one.

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **Minutes** using `references/minutes-template.md`: header, attendees
   table (name, company, role, attendance), old business, new business, and
   any standing topics the meeting covered. Each item table has columns:
   item no., topic, discussion / update, type, owner, due, status, source.
2. **Decisions register** with columns: item no., decision, decided by (as
   stated in the source), date, source.
3. **Action-item log** with columns: ID, item, owner, due, status, source.
   The ID is the minutes item number, with a letter suffix when one item has
   several actions (for example, 3.04a).
4. **Attribution and transcript notes**: unclear speakers, inaudible or
   missing segments, and statements you could not attribute.
5. **Open questions / assumptions**, **Sources reviewed**, and the footer.

If the user asks for a file, produce the minutes as a Word document and the
action-item log as an Excel workbook with the same columns, so it can be
updated next meeting.

## Quality bar

Before you answer, check the draft against the checklist in
`references/carry-forward-rules.md` and fix anything that fails. Minutes are
not ready if any previous open item is missing, any old item was renumbered,
any statement is attributed without support in the source, or any discussion
is presented as a decision.

## Example prompts

- "Here's the Teams transcript from today's OAC meeting and last week's
  minutes. Write meeting 14 minutes and carry the open items forward."
- "Turn my handwritten notes from the coordination meeting into minutes and
  an action log in Excel."
- "What did we actually decide in the progress meeting, and who owns the
  follow-ups?"
