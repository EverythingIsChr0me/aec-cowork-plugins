# Carry-forward, classification and attribution rules

## 1. Item numbering

- Format: `{meeting no.}.{sequence}`, with the sequence as two digits
  (for example, `3.04` is the fourth item first raised in meeting 3). If the
  previous minutes use a different but consistent scheme, keep theirs and
  say so under *Open questions / assumptions*.
- An item keeps its number for its whole life. Never renumber, reuse or
  merge numbers. If two items turn out to be the same, keep both, mark the
  later one `Void - duplicate of [no.]`.
- New business in meeting N starts at `N.01` and runs in order of
  discussion or agenda.
- One item may carry several actions. Give them letter suffixes in the
  action log (`3.04a`, `3.04b`).
- The meeting number itself follows the firm profile `numbering.meeting`
  pattern. If the sequence number is unknown, use `TBD` and ask.

## 2. Carrying items forward

| Prior status | This meeting | Result in these minutes |
| --- | --- | --- |
| Open / In progress | Discussed, progress | Old business, add dated update, keep or update status |
| Open / In progress | Discussed, completed or agreed closed | Old business, update, status `Closed`; drop it next meeting |
| Open / In progress | Not discussed | Old business, "No update recorded [date]", status unchanged |
| Answered - pending review | Confirmed by the reviewer | `Closed`, cite the source |
| Closed or Void last meeting | Any | Not carried; reopen as a new item only if the source raises it again, and reference the old number |

- Keep the prior update lines under each old item, newest last, each with
  its meeting date, so the history reads in order. If the history gets long,
  keep the original description plus the last three updates and say
  "earlier updates in previous minutes".
- Do not change an owner or due date unless the source shows the change.
- Items with a due date before the meeting date and status not `Closed`
  get the note `Past due`. Do not judge why.

## 3. Classification tests

| Type | Test (must be met in the source) | Example phrasing in minutes |
| --- | --- | --- |
| Decision | A person with apparent authority states agreement, approval or direction, or the group explicitly agrees, and the outcome is clear | "Decision: Owner directed the contractor to proceed with option B." |
| Action | Someone is asked or volunteers to do something, or a deliverable is requested | "Action: Contractor to submit revised schedule." |
| Information | A status or fact is reported with no request or decision | "Contractor reported steel deliveries complete." |
| Discussion - no decision | A topic was discussed but no outcome was stated | "Discussed. No decision recorded. Owner to confirm direction." |

- "We should", "probably", "let's look at" and "I think" are not decisions.
- A decision that may change contract sum, time or scope is recorded as
  stated, with the note "Potential change - handle under the contract's
  change provisions." Minutes do not authorize changes.
- Owner perspective: a decision that touches a GMP area, qualified system or
  C&Q milestone is recorded only as stated and is flagged
  "Quality review required".

## 4. Attribution rules

- Attribute a statement to a named person only when a speaker label, the
  notes, or the attendance record ties the statement to that person.
- Automated transcript speaker labels can be wrong. Note in *Attribution and
  transcript notes* that attribution relies on transcript labels.
- If only the company or role is known, attribute to it ("Architect
  stated"). If nothing is known, write "Discussed" or `[speaker unclear]`.
- Never infer a speaker from context, topic or job title.
- Never attribute a decision to someone who only reported it second-hand;
  write "Contractor reported that the owner had approved ..." and cite it.
- Paraphrase neutrally. Do not characterize tone, intent or behavior.
- Leave out side conversations, personal remarks, and anything a speaker
  asked to keep off the record. Do not add personal contact details.
- Commitments and decisions may be quoted briefly when exact wording
  matters; cite the timestamp.

## 5. Dates and sources

- Use the firm profile `date_format`.
- Cite each entry to its source: transcript timestamp (`[Transcript,
  00:14:32]`), notes page (`[Notes, p. 2]`) or prior minutes
  (`[Minutes MTG 13, item 3.04]`).
- Convert relative dates only from a stated anchor date and show the
  conversion in a note (for example, "next Friday" from a meeting dated
  2026-03-04 becomes 2026-03-06).

## 6. Quality checklist (every set of minutes must pass)

- [ ] Meeting number follows `numbering.meeting` or is `TBD`.
- [ ] Attendees come only from the attendance record, invitation or
      transcript participants.
- [ ] Every open item from the previous minutes appears in old business
      under its original number.
- [ ] No old item renumbered; new items start at `{meeting no.}.01`.
- [ ] Every entry is typed Decision, Action, Information or
      Discussion - no decision.
- [ ] Every decision is supported by an explicit statement in the source.
- [ ] Every named attribution is supported by a speaker label, notes or
      attendance record.
- [ ] Every action has an owner or `TBD - confirm`, and a due date or blank.
- [ ] No item marked `Closed` without support in the source.
- [ ] RFI, submittal, PCO and drawing numbers match the source exactly.
- [ ] Potential changes flagged; owner profiles flag Quality review items.
- [ ] Open questions / assumptions and attribution notes are present.
