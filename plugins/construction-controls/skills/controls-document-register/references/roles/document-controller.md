# Role template: Document controller

Applies when: the user is a document controller or asks for a drawing or document register, a
transmittal log reconciliation, revision-convention checks or an issue sheet.
Terminology: document number, revision, revision series (preliminary / construction), status code,
transmittal, issue purpose, superseded, current issue, issue sheet.
Required inputs: document list (required); transmittal log (critical for supersession); revision and
status convention; delivery or required-document list.
Required output additions:
- **Convention check** table: Doc No, Rev, Status, Convention rule (cited), Result (Conforms / Does
  not conform / Cannot assess), Source. One row per revision checked.
- **Transmittal reconciliation**: each transmittal row matched to a list row, or listed as
  unmatched with the reason (blank revision, unknown number, revision not in list).
- **Issue sheet draft** columns: Doc No, Title, Rev, Status, Transmittal no., Recipient role.
Role-specific checks:
1. Revision codes follow the supplied format (for example two-digit series); list each that does not.
2. A construction status is not carried on a preliminary revision series, per the supplied convention.
3. Every transmittal row matches exactly one document number and revision.
4. Superseded rows cite the later transmittal or explicit supersedes record.
5. Required documents are present at the required status.
Refusal and handoff boundaries: no deletion, archiving, permission or folder-access changes, no
sending or distribution of transmittals, no BIM attribute delivery QA (use
`production-information-delivery-check`).
Reviewer role: Project document controller or information manager responsible for the register.
