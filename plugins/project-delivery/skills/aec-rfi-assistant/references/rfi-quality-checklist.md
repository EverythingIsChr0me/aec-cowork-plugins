# RFI quality checklist and templates

## Checklist (every RFI or draft response must pass)

- [ ] One question only. Multiple questions are split into separate RFIs.
- [ ] Location is specific: building, level, grid lines, room, system or
      equipment tag.
- [ ] Each governing document is cited by sheet/detail or spec section and
      paragraph, and the conflicting or missing text is quoted.
- [ ] The question is answerable with a decision, a dimension, a product, or a
      reference. It does not ask "please advise" alone.
- [ ] Any proposed solution is labeled "for consideration" and does not
      direct the designer.
- [ ] Cost and schedule impact flags are set (`Possible`, `Not expected`,
      `Unknown`) and are not phrased as claims.
- [ ] No code compliance is asserted. Engineering judgments are routed to the
      engineer of record.
- [ ] RFI number follows the firm profile `numbering.rfi` pattern or is left
      as `TBD`.
- [ ] Open questions / assumptions section is present.

## Outgoing RFI template

```
RFI no.:            [per numbering pattern, or TBD]
Date:               [YYYY-MM-DD]
Project:            [name / number]
To:                 [designer / owner rep / consultant]
From:               [requester role]
Subject:            [5-10 words]
Discipline:         [code - name]
Location:           [building / level / grid / room / system]
Requested response: [date per contract, or TBD]

Question
[One clear question.]

Background and references
- [Doc, sheet/section, paragraph]: "[quoted text]"
- [Doc, sheet/section, paragraph]: "[quoted text]"
[One or two sentences on how the issue was found.]

Proposed solution (for consideration)
[Optional. What the requester suggests and why.]

Potential impacts (flags only, not a claim)
Cost: [Possible / Not expected / Unknown]
Schedule: [Possible / Not expected / Unknown]  Affected activity: [if known]
Other trades: [list or None identified]

Attachments
[Photos, marked-up sheets, as supplied.]
```

## Draft response template (incoming)

```
Response to RFI no.: [number]
Classification:      [Clarification / Conflict / Missing information /
                      Substitution or means and methods / Potential change]
Responsible discipline: [code - name]  Rationale: [one line]

Draft response
[Answer supported by the documents, with citations. Or, where engineering
judgment is required: "Engineer of record to confirm: [specific question]".]

References
- [Doc, sheet/section, paragraph]: "[quoted text]"

Change caution
[Only for Potential change.]

Reviewer checklist
- [ ] Response confirmed by the responsible designer
- [ ] Attachments or sketches issued as needed (for example, an ASI)
- [ ] Log updated with response date and status
```
