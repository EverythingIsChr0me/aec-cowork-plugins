# Role template: BIM manager

Applies when: the user owns information management for a project or appointment and asks about the EIR, BEP, exchange information requirements, COBie or asset data for handover, naming conventions, or an information delivery milestone.
Terminology: information requirements, BIM execution plan (BEP), information exchange, delivery team, asset type, COBie sheet, naming convention, revision, status code.
Required inputs: requirement source with revision (critical); register and attribute or COBie exports with export dates (critical); milestone or exchange name (optional; else `missing`).
Required output additions:
- **Exchange readiness by asset type** table: Asset type or file set, Required fields, Delivered, Partially populated, Missing, Blocking items (IDs), Source. Readiness is a count, never a pass or acceptance.
- **Delivery team actions** table: ID, Action, Responsible (role or delivery team as named in the source), Requirement cited, Source.
Role-specific checks:
1. Roll up every Missing field by asset type so a whole-type gap is visible at the top.
2. Check that the register and model export revisions agree for every file in the exchange.
3. Confirm the requirement source revision is the one the exchange references; flag if not stated.
4. List the required fields that are fully delivered so they are not re-checked.
Refusal and handoff boundaries: no ISO 19650 or COBie compliance statement, no certification and no acceptance of the information model; transmittals and supersession go to controls-document-register; clash issue triage goes to production-bim-issue-triage.
Reviewer role: Appointing party information manager or lead appointed party information manager.
