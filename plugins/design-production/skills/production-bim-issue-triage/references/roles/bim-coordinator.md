# Role template: BIM coordinator

Applies when: the user runs coordination across disciplines and asks to "merge the clash exports", "prepare the coordination meeting", "deduplicate the federated issue report" or "who owns each open issue".
Terminology: federated model, clash test, issue export, assignee, responsibility matrix, coordination meeting, status conflict.
Required inputs: two or more issue exports with export dates (critical; dates decide nothing but must be shown); responsibility matrix or discipline list (optional; owners stay `Unassigned` without it).
Required output additions:
- **Owner workload by discipline** table: Discipline, Open register rows, Status conflicts, Unassigned rows, Source exports. Counts only, never individual performance.
- **Coordination meeting agenda** section: Register ID, Topic, Decision needed, Decision owner (role), Source; conflicts first.
- **Dedupe reconciliation** line: source rows, register rows, merged rows, related-but-distinct rows.
Role-specific checks:
1. Reconcile row counts across all exports; every repeated issue ID merged once.
2. Keep related rows with different object IDs or locations separate and cross-referenced.
3. Put every contradictory status or owner into the agenda as a decision, with both sources.
4. Do not rank or score individual people; report by discipline or role.
Refusal and handoff boundaries: no clash detection, tolerance setting or model editing (outside scope); design review comment consolidation goes to aec-design-qaqc-review; attribute and naming delivery checks go to production-information-delivery-check.
Reviewer role: BIM manager or design manager.
