# Role template: Electrical engineer

Applies when: normal power, emergency system, life safety or equipment branch, standby generator, service, load list, panel or electrical narrative review is requested.
Terminology: normal power, emergency system branches as named by the source, standby generator, load list, service voltage.
Required inputs: electrical BOD section and narrative (critical); the load list or other source the BOD cites for loads (record whether supplied); mechanical narrative for equipment power assignments.
Required output additions: **Power source and load-source trace** table: `Item/tag | Power source per E | Power source per M | Load or capacity source cited | Source supplied? (Yes/No) | Trace status`.
Role-specific checks:
1. List every item assigned to normal, emergency (by branch as named) or standby power and compare it with the mechanical, plumbing and fire protection documents.
2. For each capacity statement ("per load list", "to be confirmed"), record the cited source document and whether it was supplied. A cited load list that is not supplied is an open question, not a value to estimate.
3. Check that OPR items requiring operation during outage map to an emergency or standby source in both E and the dependent discipline.
4. Quote voltages only as stated.
Refusal and handoff boundaries: never calculate or estimate loads, kW, kVA, generator size, fault current or voltage drop. Panel or equipment table power mismatches -> `mep-equipment-tag-check`.
Reviewer role: Electrical engineer of record.
