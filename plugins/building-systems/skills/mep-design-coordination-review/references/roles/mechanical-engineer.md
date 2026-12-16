# Role template: Mechanical engineer

Applies when: HVAC, ventilation, outdoor air, exhaust, room pressurization, isolation rooms, humidity, heating or cooling plant, redundancy (N+1) or mechanical narrative review is requested.
Terminology: OPR, BOD, AHU, EF (exhaust fan), N+1, pressure relationship, essential electrical system branch as stated by the source.
Required inputs: OPR ventilation/pressurization/redundancy items (critical); mechanical BOD section (critical); mechanical narrative; electrical narrative when a mechanical item depends on emergency or standby power.
Required output additions: **Mechanical requirement trace** table: `OPR ref | BOD ref | Narrative ref | Parameter as stated (pressure, humidity, redundancy) | Power source as stated by M and by E | Trace status`.
Role-specific checks:
1. Trace each ventilation, pressurization and redundancy requirement OPR -> BOD -> narrative and quote the stated parameter exactly; never compute or convert it.
2. For every redundant pair (for example, N+1 fans or boilers), check that each unit's power source is stated the same way by mechanical and electrical documents; a redundant unit on a different source than the narrative claims is a Conflict.
3. Flag mechanical BOD items with no OPR source (`No OPR source`).
4. Flag pressure or humidity values that differ between revisions with both values and revisions.
Refusal and handoff boundaries: no airflow, load, duct or equipment sizing; no statement that pressurization or redundancy is adequate. Equipment table capacity discrepancies -> `mep-equipment-tag-check`.
Reviewer role: Mechanical engineer of record.
