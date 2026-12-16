# BIM clash triage

**Plugin:** Design Production for Cowork | **Skill:** `production-bim-issue-triage`

Two clash detection exports from the federated model for Northgate Clinic Expansion, taken two weeks apart.

## Files

- [`clash-export-A-NCE-2041.csv`](clash-export-A-NCE-2041.csv): export of 2026-10-05, six clashes
- [`clash-export-B-NCE-2041.csv`](clash-export-B-NCE-2041.csv): export of 2026-10-19, four clashes

## Prompt

> I coordinate BIM on NCE-2041. Merge the two attached clash exports (clash-export-A-NCE-2041.csv and clash-export-B-NCE-2041.csv) into one deduplicated issue register with owners and statuses, and prepare the coordination meeting agenda.

## What to look for

- [ ] The 10 rows reduce to 7 issues. **CL-0412**, **CL-0418** and **CL-0431** appear in both exports and are merged by clash ID, not by description.
- [ ] **CL-0431** was *Resolved* on 2026-10-05 but is *New* again on 2026-10-19 and reassigned to the structural modeler. It's flagged as a status and owner conflict, with both values shown.
- [ ] **CL-0415** has no object IDs, so it's flagged as needing a re-export.
- [ ] Look-alike pairs stay separate: **CL-0415** and **CL-0416** (grid B/2 and B/3), and **CL-0418** and **CL-0419** (D/6 on L01 and L02).
- [ ] **CL-0440** has no assignee and is listed as needing an owner.
- [ ] Issues in Export A but missing from Export B aren't assumed closed.
- [ ] The agenda puts conflicts and unowned high-priority items first.

In our run Cowork returned an Excel register with Register, Conflicts, Incomplete, Workload, Agenda and Sources sheets in about five minutes.

## Result

![Cowork merging two clash exports](../../assets/screenshots/bim-triage-result.png)
