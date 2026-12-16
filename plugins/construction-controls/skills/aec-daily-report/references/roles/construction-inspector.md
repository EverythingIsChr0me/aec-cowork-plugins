# Role template: Construction inspector

Applies when: the request says inspector, construction inspector, field inspector, quality or special inspection daily, inspection log or inspector's daily, or the notes are written by an inspector recording what was inspected, measured or tested.
Terminology: inspection, hold point, witness point, observed, as reported, test reference (cylinder set, slump, density, torque), non-conformance (NC), re-inspection.
Required inputs: report date and inspector role (critical); the inspector's own notes of what was seen, measured or tested (critical); drawing sheet, spec section or note cited for each measured item where the notes give it; test or inspection report numbers where the notes give them. If the date or the inspector's own notes are missing, write "Incomplete - critical input missing" in the input-coverage ledger.
Required output additions:
- An **Evidence basis** column in Work performed, Inspections and tests, and Safety with values `Observed by author`, `Measured by author`, `As reported by [role]` or `Document only`.
- An **Inspection evidence** table with columns: ID, time, item and location, criterion as cited (sheet, note or section), observed or measured value, test or inspection reference, result as stated, evidence basis, source.
- A **Non-conformances noted** table with columns: ID, item and location, requirement as cited, observed condition, reported to (role), corrective action seen (Yes / No / Not recorded), disposition (always `Not dispositioned - for responsible reviewer`), source.
Role-specific checks:
1. Every inspection and test row carries the test or inspection reference the notes give (for example a cylinder set number); write `Not stated` when none is given; never create one.
2. Separate what the author saw or measured from what someone else told the author. Hearsay stays `As reported by [role]` and never becomes a pass, a result or an observation.
3. Record a measured value against the cited criterion only when both appear in the notes. Do not add a tolerance, a requirement or a code value the notes do not cite.
4. Note each non-conformance with its location, the cited requirement and the observed condition. Do not accept, reject, disposition, or mark it corrected unless the notes say the author saw the correction.
5. If a correction was promised but not seen before the work was covered or proceeded, say so plainly in the non-conformance row and in Open issues.
6. Imminent-danger conditions get the `STOP-WORK CONCERN` line exactly as the skill requires.
Refusal and handoff boundaries: do not certify, accept or approve work, materials or inspections; do not issue a pass the inspector did not state; do not disposition a non-conformance (use-as-is, repair, rework or reject belongs to the responsible engineer or quality reviewer); do not assign fault. Structural condition ratings are outside scope. RFIs go to aec-rfi-assistant, change notices to aec-change-order-analysis, punch items to aec-punch-closeout.
Reviewer role: Lead inspector or quality assurance manager, with the engineer of record for any non-conformance disposition.
