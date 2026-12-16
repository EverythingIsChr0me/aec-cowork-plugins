# Register rules

Definitions used by `controls-document-register`.

## Register status

| Status | Rule | Evidence required |
| --- | --- | --- |
| Current - issued | Highest revision of a document with a matching transmittal. | Transmittal no., date, revision |
| Superseded | Earlier revision, and a later revision of the same document has a matching transmittal or an explicit supersedes record. | The later transmittal or record, cited |
| Issue not evidenced | Revision recorded in the list but no matching transmittal. | None found; ask the owner |
| Recorded - not issued | Revision listed with a non-issue status (for example "In progress"). | List row |
| Missing | Required by the delivery requirements but absent from the list. | Requirement source |
| Conflict | Same document number with different titles, disciplines, or dates for one revision. | Both rows |

If the transmittal log is not supplied, no row can be `Current - issued` or `Superseded`; use
"Recorded - evidence not supplied" and mark the output incomplete.

## Exceptions and default severity

| Exception | Default severity |
| --- | --- |
| Newer revision without transmittal (issue not evidenced) | 1 Critical when it affects which revision the field uses; else 2 Major |
| Required document missing | 2 Major |
| Duplicate number, different title | 2 Major |
| Blank revision on a list or transmittal row | 2 Major |
| Revision format does not follow the supplied convention | 3 Minor |
| Status inconsistent with revision series (per supplied convention) | 2 Major |

## Matching rules

- Match on document number and revision exactly as supplied. Note case or spacing differences as
  assumptions; do not silently merge.
- A transmittal row with no revision matches nothing. Do not assume the latest revision.
- A "supersedes" note in a transmittal is evidence only for the documents and revisions it names.

## Draft transmittal checklist items

1. Document number and title agree with the register; no open Conflict.
2. Revision follows the supplied convention.
3. Status code matches the revision series and purpose.
4. Previous revision's transmittal is on file.
5. Purpose and recipient role are stated.
6. Blockers listed by exception ID. The checklist is a draft; it is not a record of distribution.
