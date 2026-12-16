# Register template, decision-state tests and exception types

## Register columns (one row per entry)

| Column | Rule |
| --- | --- |
| ID | Keep the existing ID. New: next free number in the series (`R-`, `A-`, `I-`, `D-`). |
| Project ID | Exactly as stated in the source. Blank stays `Not stated - confirm`. |
| Type | Risk, Assumption, Issue or Decision. |
| Title | Short; source wording where possible. |
| Owner | As stated in the source. Otherwise `TBD - not stated in source`. |
| Raised | Date first recorded in a source. |
| Review or due date | As stated. Blank stays blank. |
| Status | `Open`, `In progress`, `Answered - pending review`, `Closed`, `Void`. Closed only with cited closure evidence. |
| Decision state | Decisions only; see the tests below. |
| Likelihood / impact | Only if the source rates them; copy the source scale. Otherwise `Not rated in source`. |
| Linked IDs | Risk to assumption, issue to realized risk, decision to issue or risk. Label inferred links **Inference**. |
| Evidence class | Observed in source, Source-reported interpretation, Assumption, Suggestion. |
| Source | Document, date, item or page, for example `[SR-14, item 3]`. |

## Decision-state tests

| State | Test that must be met in a cited source |
| --- | --- |
| Agreed - recorded | Explicit agreement or direction ("confirmed", "we approve", "proceed with") by a party the source shows acting for the deciding organization, and any written confirmation the contract requires is cited. |
| Proposed - not agreed | An option was raised ("we could consider", "we should", "maybe", "suggest") and no agreement is recorded. |
| Pending | A decision is required and the source says it is awaited. |
| Conflicting evidence | Sources disagree on whether or when it was agreed. Show both; ask who can confirm. |
| Superseded | A later cited decision replaces it; keep the old row and link the new ID. |

Never write `Agreed - recorded` for an assistant suggestion, a silence, or a
statement by a party the source does not show acting for the decider.

## Exception types (Register exceptions table)

| Exception | Trigger | Proposed reviewer action |
| --- | --- | --- |
| Possible duplicate | Two IDs describe the same event, object and cause | Keep both; propose merge or `Void - duplicate of [ID]` for the owner to confirm |
| Owner missing | Owner blank or `TBD` on an open entry | Ask the register owner to assign; do not assign |
| Project ID missing | Program item without a project ID | Keep in the unassigned list; exclude from every project count |
| Review date passed | Open entry, review date before the status date | Ask for an update; do not change status |
| Conflicting values | Two sources give different owner, date, status or decision state | Show both with citations |
| Unlinked issue | Issue that a source ties to a risk not linked in the register | Propose the link |

Not an exception: a `Closed` entry whose closure is cited, even if its review
date is in the past.

## Program view

| Project ID | Open risks | Open issues | Open assumptions | Decisions agreed | Decisions proposed or pending | Owner missing |
| --- | --- | --- | --- | --- | --- | --- |

- Values (exposure, contingency, float) are listed per project with unit,
  currency and basis. Add them across projects only when all three are stated
  and identical; otherwise write "Not aggregated - different unit, currency or
  basis".
- **Unassigned project ID** list sits below the table and is not counted in it.
