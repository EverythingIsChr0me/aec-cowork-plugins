# Daily report template and checklist

## Checklist (every daily report must pass)

- [ ] Report number follows the firm profile `numbering.daily_report` pattern
      or is `TBD`; the date is one calendar day only.
- [ ] Weather uses only what the notes state. If absent: `Not recorded in
      field notes`, plus an open question. No looked-up or estimated weather.
- [ ] Every row has a Source citation to the note, transcript timestamp,
      photo caption or message it came from.
- [ ] Manpower is by company and trade. No worker names. Totals are marked
      `partial` when some counts are missing.
- [ ] Quantities, percent complete, durations and times appear only where
      stated.
- [ ] Inspection results are recorded as stated. No "passed", "approved" or
      "accepted" unless the source says so, and then attributed to the
      inspector.
- [ ] Delays record the stated cause and reporter. No fault, entitlement or
      blame language.
- [ ] Safety entries refer to people by role, omit medical detail, and
      include the competent-person sentence.
- [ ] `STOP-WORK CONCERN` line at the top if any note describes an
      imminent-danger condition.
- [ ] Follow-up flags point to the right skill or process and are not drafted.
- [ ] Owner perspective (if the profile says owner): titled as an observation
      report; contractor data marked observed or as reported; no direction of
      means and methods.
- [ ] Every section heading is present; empty sections say `None reported.`
- [ ] Open questions / assumptions, Sources reviewed and footer present.

## Fact discipline

| Note says | Write | Do not write |
| --- | --- | --- |
| "rain in the morning" | Rain reported in the morning | 0.4 in. rain, 7:00-11:00 |
| "inspector came for the slab, ok" | Inspector reviewed slab; noted as "ok" in notes | Slab inspection passed |
| "elec crew 6 guys" | Electrical subcontractor: 6 (company not stated) | ABC Electric: 6 workers, 8 hrs |
| "waited on pump truck 2 hrs" | Placement delayed about 2 hours; cause reported: pump truck arrival | Supplier caused a 2-hour delay |
| "Mike cut his hand" | Worker (role not stated) reported a hand laceration; first aid per notes | Mike [name] cut his hand |

## Report template

```
DAILY REPORT  (or: OWNER'S REPRESENTATIVE DAILY OBSERVATION REPORT)
Report no.:   [per numbering.daily_report, or TBD]
Project:      [name / number]
Date:         [YYYY-MM-DD]     Shift: [day / night / hours if stated]
Prepared by:  [role]           Report type: [Contractor daily / Owner's observation]

[STOP-WORK CONCERN: only if applicable - what was reported, where, and
whether the notes say it was corrected.]

Summary
[3-6 lines: key work, headcount if stated, delays, safety status, actions
needed and by whom.]

1. Weather (as reported)
| Time | Conditions | Temperature | Precipitation | Wind | Impact on work | Source |

2. Manpower
| ID | Company | Trade | Discipline | Headcount | Hours | Area | Source |
Total: [n] ([complete / partial - counts missing for ...])

3. Equipment
| ID | Equipment | Company | Status | Hours | Area | Source |

4. Work performed (by area)
| ID | Area | Discipline | Activity | Quantity / progress | Company | Source |

5. Deliveries
| ID | Time | Supplier | Material | Quantity | Received by (role) | Condition / notes | Source |

6. Inspections and tests
| ID | Time | Inspector (agency or role) | Item inspected | Result as stated | Follow-up | Source |

7. Visitors
| ID | Time | Organization | Role | Purpose | Source |

8. Delays and impacts
| ID | Activity affected | Duration | Cause as reported | Reported by | Possible time impact | Source |

9. Safety
| ID | Type | Description | Area | Action taken | Status | Source |
This report supports, and does not replace, the competent person and the
site safety plan.

10. Open issues
| ID | Issue | Owner (role) | Date raised | Status | Source |

11. Follow-up flags (not drafted)
| ID | Flag | Entry ref | Reason | Suggested skill or process | Source |

Open questions / assumptions
- [Question] - [who should answer]

Sources reviewed
- [Document / transcript / photo set, date]

Draft for professional review - not a professional determination.
```

## ID conventions inside the report

Use a short prefix per section with a running number so entries can be
referenced from the flags table: `MP-1` manpower, `EQ-1` equipment, `WP-1`
work performed, `DL-1` deliveries, `IN-1` inspections, `VS-1` visitors,
`DY-1` delays, `SF-1` safety, `OI-1` open issues, `FL-1` flags.

## Follow-up flag triggers

| Trigger in the notes | Flag | Route to |
| --- | --- | --- |
| Drawing or spec conflict, missing dimension, "who decides", work on hold for an answer | Possible RFI | aec-rfi-assistant |
| Extra or directed work, differing site condition, rework from a design change, owner or designer delay, standby time | Possible change notice | aec-change-order-analysis |
| Injury, first aid, property damage, near miss, spill or release | Incident report needed | Site incident reporting process |
| New task, changed method, new crew, hazard without controls | JHA review | aec-safety-jha |
| Damaged, incomplete or defective installed work | Punch / deficiency | aec-punch-closeout |
| Topic needs a decision at the next OAC or coordination meeting | Meeting agenda item | aec-meeting-minutes |

A flag is not notice under the contract. Remind the user to check the
contract's notice provisions and time limits.

## Owner's representative additions

When the firm profile perspective is owner, add these rows where the notes
support them (in the Work performed, Safety or Open issues tables):

- Access to or work adjacent to operating or controlled areas, and the permit
  or gowning requirement stated in the profile's site rules.
- Quality, commissioning or qualification witness points attended or missed.
- Work observed on systems the profile identifies as needing change control,
  with the change control reference only if the notes give it.
- Observed variances from approved submittals or documents, as observations,
  routed as follow-up flags rather than directions to the contractor.
