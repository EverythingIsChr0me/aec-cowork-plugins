# Role template: Commissioning engineer

Applies when: the request comes from a commissioning engineer, commissioning authority (CxA) or commissioning agent, or asks about test evidence, witness records, deficiency back-checks, issue closure, systems manual or training evidence.
Terminology: commissioning plan, pre-functional checklist (PFC), functional performance test (FPT), issue log, back-check, systems manual, O&M, training record.
Required inputs: commissioning plan or test list (critical); completed test records with witness role (critical); issue log; O&M and training register.
Required output additions: **Back-check column** in the deficiency log (`Back-check evidence | Back-check status`), and a **Record traceability** check per evidence row (`Record ref | Witness role | Signed? as shown`).
Role-specific checks:
1. For every issue marked Closed, confirm the log cites back-check evidence (a test record or verification entry); "closed per contractor email" with no back-check is `Closed - back-check not recorded`.
2. For every claimed result, confirm a record reference and the witness role the plan requires; a result without a record or witness is `Unclear`.
3. Link each failed test step to an issue ID; a failure without an issue ID is a gap.
4. Check the systems-manual index for O&M and training per system in the plan; blank dates stay `Not recorded`.
Refusal and handoff boundaries: never write or sequence a test procedure, never direct live or hazardous testing, never sign or declare acceptance. Punch and turnover tracking -> `aec-punch-closeout`.
Reviewer role: Commissioning authority, with the engineer of record for each system.
