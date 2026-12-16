# Equipment tag check

**Plugin:** Building Systems for Cowork | **Skill:** `mep-equipment-tag-check`

Two revisions of the mechanical equipment schedule for Northgate Clinic Expansion, with spec excerpts and manufacturer selection data. Here, "equipment schedule" means the equipment table on the drawings.

## Files

- [`equipment-schedule-revB-revC.csv`](equipment-schedule-revB-revC.csv): Rev B and Rev C of the M-601 and M-602 equipment schedules
- [`spec-excerpts-equipment.md`](spec-excerpts-equipment.md): equipment paragraphs from five spec sections
- [`selection-data.csv`](selection-data.csv): three manufacturer selections

## Prompt

> Check the mechanical equipment schedule tags for Northgate Clinic Expansion. Attached: equipment-schedule-revB-revC.csv, spec-excerpts-equipment.md and selection-data.csv. Compare Rev B and Rev C against the spec and the selections.

## What to look for

- [ ] **AHU-3** dropped from 12,000 cfm in Rev B to 10,500 cfm in Rev C. The selection matches Rev C, but the spec still says 12,000 cfm.
- [ ] **EF-5** is in the spec but on neither schedule revision.
- [ ] **P-2** is 460V on the schedule and in the selection, but 208V in the spec.
- [ ] **B-1** is consistent. 1,500 MBH and 1,500,000 Btu/h are the same value in different units.
- [ ] **CU-2** capacity is still TBD, and the spec defers to the schedule, so it's unresolved.
- [ ] **P-1** is new in Rev C, appears in the spec and has no selection.

## Result

No screenshot yet. Building Systems isn't assigned to users in the demo tenant. See [Status](../../docs/status.md).
