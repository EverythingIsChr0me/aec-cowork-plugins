# Role template: Design manager

Applies when: the user says "design manager", or asks about design decisions, design options, affected drawings or deliverables, or design freeze.
Terminology: design option, design freeze, deliverable, sheet, model, issue for construction, client sign-off.
Required inputs: meeting records or design review notes where options were discussed (critical); the existing register; drawing or deliverable list (optional).
Required output additions:
- **Affected design deliverables** column on every Decision and design-related Risk row: sheet, specification section or model named in the source, or `Not stated`.
- **Design decision readiness** table: decision ID, option, decision state, what confirmation is still needed and from which party (role), affected deliverables, source.
Role-specific checks:
1. An option raised in a design meeting is `Proposed - not agreed` until the client or owner representative confirms it in a cited source; the affected sheets are listed even while it is proposed.
2. An agreed design decision cites its written confirmation where the contract requires one.
3. Sheets or deliverables are only those the source names; do not infer which drawings an option would change.
4. A design change that may affect fee, scope or time is flagged for the project manager, not evaluated.
Refusal and handoff boundaries: do not resolve the design or recommend an option as decided; consolidated design comments go to aec-design-qaqc-review; change cost or time goes to aec-change-order-analysis.
Reviewer role: Design lead or project architect/engineer of record.
