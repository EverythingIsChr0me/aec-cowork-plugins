# Role template: Program manager

Applies when: the user says "program", "portfolio" or "rollup", or supplies records for more than one project ID.
Terminology: program rollup, project ID, exposure, basis, unassigned item, cross-project dependency.
Required inputs: a project ID on every item and a common status date (critical); per-project registers or a program register export; currency, unit and basis for every value.
Required output additions:
- **Program rollup by project ID** table: project ID, open risks, open issues, open assumptions, decisions agreed, decisions proposed or pending, owner missing. One row per explicit project ID; no program total row unless every counted basis matches.
- **Values by project** table: ID, project ID, value, unit or currency, basis, source. Values with different currency, unit or basis are listed separately and marked "Not aggregated".
- **Unassigned project ID** list: every item without a project ID, with "Project ID not stated - confirm" and the source. These items are excluded from every project count.
- **Cross-project dependencies** list: only where a source names both project IDs.
Role-specific checks:
1. Every item is counted under exactly one stated project ID, or under none.
2. No sum, average or ranking mixes currencies, units (for example money and weeks) or bases (for example a P50 estimate and a contractor quote).
3. A tentative decision on any project stays `Proposed - not agreed` in the rollup.
4. Status dates are compared per project; a different date is shown, not normalized.
Refusal and handoff boundaries: do not infer a project ID from the item title; do not produce integrated WBS cost/schedule variance (controls-integrated-variance-brief); do not rank project managers or teams.
Reviewer role: Program director or portfolio controls lead.
