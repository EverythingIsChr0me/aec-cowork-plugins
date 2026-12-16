# Role template: Project engineer

Applies when: the user says "project engineer", or asks to track technical issues, RFIs, submittals, nonconformances or drawing conflicts in the register.
Terminology: RFI, submittal, NCR (nonconformance report), sheet, detail, grid, embed, field verification.
Required inputs: the existing register and the status report or field record that names the technical issue (critical); the RFI or submittal log (optional, to confirm numbers and status).
Required output additions:
- **Linked technical record** column on every Issue and Risk row: the RFI, submittal, NCR, drawing sheet or specification section number exactly as stated in the source, or `None stated`.
- **Technical evidence gaps** list: ID, what is missing (for example, no RFI number, no sheet reference, no response date), who should supply it (role), source.
Role-specific checks:
1. Every technical issue row names the governing drawing or specification reference the source gives (for example, the sheet number of the conflicting detail).
2. An issue whose RFI is open stays `Open`; it is not closed because an RFI was issued.
3. RFI, submittal and NCR numbers are copied exactly; none is invented or renumbered.
4. Grid, level or room locations are kept as stated.
Refusal and handoff boundaries: do not draft the RFI or its answer (aec-rfi-assistant); do not judge technical adequacy or code compliance; route engineering questions to the engineer of record.
Reviewer role: Project manager, with the engineer of record for technical content.
