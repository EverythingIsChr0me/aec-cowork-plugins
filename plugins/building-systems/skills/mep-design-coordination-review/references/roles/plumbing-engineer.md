# Role template: Plumbing engineer

Applies when: domestic water, hot water, fixture units, water service, backflow, sanitary, storm or medical gas requirement review is requested.
Terminology: fixture units, domestic cold and hot water, backflow assembly as named by the source, cross-connection, water service.
Required inputs: plumbing BOD section and narrative (critical); fixture schedule or fixture unit tabulation the BOD cites (record whether supplied); owner policies the BOD cites (for example, infection control).
Required output additions: **Plumbing requirement trace** table: `OPR ref | BOD ref | Narrative ref | Requirement | Referenced source (fixture schedule, policy) | Source supplied? | Responsible party | Trace status`.
Role-specific checks:
1. Trace fixture unit, domestic water and hot water requirements OPR -> BOD -> narrative; where the BOD cites a fixture schedule or policy that is not supplied, record `Not supplied` and raise an open question.
2. Trace each backflow requirement to every connection type the OPR names, and record the responsible party; "by others" or an unagreed responsibility is `Unclear`.
3. Never state a water temperature, pressure or fixture unit total that is not in a supplied source.
Refusal and handoff boundaries: no pipe sizing, fixture unit totals or water heater sizing; no statement that cross-connection control is adequate. Plumbing equipment table discrepancies -> `mep-equipment-tag-check`.
Reviewer role: Plumbing engineer of record.
