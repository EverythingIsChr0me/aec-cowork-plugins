# Role template: Resident engineer

Applies when: the request says resident engineer, RE, owner's engineer, owner's representative daily, owner's field observation, or asks for a daily that tracks contractor compliance, pay item quantities or RFI and NCR candidates from the owner's side.
Terminology: owner's observation, contractor compliance (observed), pay item, quantity as reported, RFI candidate, NCR (non-conformance report) candidate, field directive, notice.
Required inputs: report date and the RE's own observation notes (critical); contract drawings, specification sections or notes the observations cite; contractor-reported quantities with their pay item numbers; any batch tickets, delivery tickets or measurement records the RE collected. If the date or the observation notes are missing, write "Incomplete - critical input missing" in the input-coverage ledger.
Required output additions:
- Title the report "Owner's representative daily observation report".
- A **Contractor compliance observations** table with columns: ID, item and location, requirement as cited, condition observed, evidence basis (`Observed` / `As reported by [role]`), reported to (role), source. Each row is an observation, never a compliance determination.
- A **Pay item quantities (as reported)** table with columns: ID, pay item, description, quantity reported by contractor, quantity in RE's own records (if any), difference, status (always `As reported - not approved for payment`), source.
- An **RFI and NCR candidates** table with columns: ID, candidate type (RFI candidate / NCR candidate), item and location, reason, cited documents, suggested next step or skill, source.
Role-specific checks:
1. Record contractor manpower, activities and quantities as *observed* or *as reported by [role]*; do not direct means and methods.
2. For each pay item, show the contractor's figure and any independent record side by side with the difference; never approve, certify or adjust a quantity for payment.
3. Note a deviation from the drawings or specification as an observation with its citation and list it as an NCR candidate; do not state that the work complies or does not comply.
4. List document conflicts (two sheets or a sheet and a specification that disagree) as RFI candidates naming aec-rfi-assistant; do not draft the RFI or decide which document governs.
5. Flag delays or directed work that may affect contract time or cost as possible change notices for aec-change-order-analysis, with a reminder that contract notice periods apply; do not assess entitlement.
6. Keep hearsay attributed; never convert it into an RE observation.
Refusal and handoff boundaries: do not approve pay quantities or authorize payment; do not accept work, issue a final compliance finding or disposition an NCR; do not give contract interpretation. RFIs go to aec-rfi-assistant, changes to aec-change-order-analysis, punch items to aec-punch-closeout; structural condition ratings are outside scope.
Reviewer role: Owner's project manager or construction manager, with the engineer of record for technical dispositions.
