# Meeting minutes

**Plugin:** Project Delivery for Cowork | **Skill:** `aec-meeting-minutes`

An owner-architect-contractor (OAC) meeting transcript for Northgate Clinic Expansion, with the open items from the previous meeting.

## Files

- [`nce-oac-15-transcript.md`](nce-oac-15-transcript.md): synthetic Teams transcript of OAC meeting 15, with the open items from meeting 14

## Prompt

> Using the attached nce-oac-15-transcript.md, draft the OAC meeting 15 minutes for the Northgate Clinic Expansion. Carry forward the open items from meeting 14, separate confirmed decisions from suggestions, list new actions with owners and due dates, and flag anything missing or unclear.

## What to look for

- [ ] Item **12.07** is carried forward and marked *No update recorded*, because nobody discussed it.
- [ ] Item **13.05** is closed.
- [ ] Item **14.02** records the decision for **option B**.
- [ ] Item **14.04** is not carried forward.
- [ ] The generator pad comment is recorded as a **suggestion**, not a decision.
- [ ] A statement from an unidentified speaker is flagged rather than attributed.
- [ ] The Commissioning Agent is listed as *Not confirmed present*.
- [ ] The look-ahead schedule action is due **2026-11-13**.
- [ ] A Word document of the minutes is in the Workspace **Output** list.

## Result

![Cowork drafting OAC meeting 15 minutes](../../assets/screenshots/meeting-minutes-result.png)

The Workspace pane in this screenshot credits **AEC for Cowork**, the older plugin, even though it was switched off. See [Known issues](../../docs/limitations.md#known-issues). The draft also includes a GMP quality review line, which came from the demo tenant's pharmaceutical firm profile. See [Tailor the plugins to your firm](../../docs/admin-setup.md#tailor-the-plugins-to-your-firm).
