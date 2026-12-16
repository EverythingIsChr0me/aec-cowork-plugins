# Source rules and proposal summary

How to find, cite, date and grade sources for AHJ screening, how to lay
out a comparison, and the proposal summary template. The rules follow
`ahj_screening.source_priority` and
`ahj_screening.must_flag_for_human_check` in the firm profile.

## Finding sources

1. Start at the agency's own website: planning, public works or
   engineering, building, stormwater, fire. Prefer the page the agency
   links as its official code or checklist over a third-party copy.
2. For municipal and county code, use the code host the agency links to
   and record the code's "current through" or last-amended date.
3. For stormwater, look for the agency's LID or stormwater manual, the
   countywide program, and the Regional Water Quality Control Board
   permit that covers the area.
4. For state requirements, use the issuing state agency's own pages
   (State Water Resources Control Board for the CGP, Caltrans for
   encroachment, the lead agency's CEQA documents).
5. Use documents the user supplies or that are in their Microsoft 365
   content (prior proposals, pre-application meeting notes, agency
   letters). Cite them by file name and page.
6. Firm experience notes are allowed only when the user supplies them;
   label each `Firm knowledge - not code`.

Never cite a URL you did not open in this session or that the user did
not supply. Never construct a URL from a pattern.

## Citation format

Each screening row cites its source by register ID. The source register
holds the detail:

| Field | Example of the form (not real data) |
| --- | --- |
| Source ID | `S-03` |
| Jurisdiction | City of [name] |
| Agency or department | Public Works - Stormwater |
| Title | [Document title as shown] |
| Location | URL, or file name and page |
| Version or adoption date | As printed on the document, or `Undated` |
| Access date | Date opened, in the profile's `date_format` |
| Age flag | `Current`, `Older than 12 months`, `Undated` |
| Used for | Category IDs, for example `C04, C06` |

In the results table, quote or closely paraphrase the trigger language
with a pinpoint (section, chapter or page as printed on the source). If
the source has no pinpoint, cite the page or heading.

## Grading sources and flags

| Condition | Action |
| --- | --- |
| Source date or last-amended date more than 12 months before today | Flag `Older than 12 months - confirm current`. Still use it, at Medium confidence at most. |
| No visible date | Flag `Undated - confirm current`; Low confidence. |
| Two sources disagree (for example a checklist and the code) | Show both with citations, flag `Conflicting sources`, do not choose; next step is to ask the AHJ. |
| Number appears only in a secondary source (consultant blog, news) | Do not use it as the basis; record it as a lead to verify and keep the result `Not found - verify with AHJ`. |
| Draft or proposed ordinance or permit | Label `Draft - not adopted`; screen against the adopted version and note the pending change as a schedule risk. |
| Firm knowledge only | Label `Firm knowledge - not code`; Low confidence. |

Confidence follows the output conventions scale (High, Medium, Low).

## Result vocabulary

| Result | Use when |
| --- | --- |
| Likely required | A cited source sets a trigger the inputs meet. |
| Possibly required - depends on [factor] | A cited trigger depends on an input that is missing or near the line. |
| Likely not triggered | A cited source sets a trigger the inputs clearly do not meet. |
| Not found - verify with AHJ | No current source found that answers the question. |

## Comparison layout

- Rows: category IDs and names. Columns: one per jurisdiction, up to
  `ahj_screening.compare_max`.
- Each cell: result, one-line basis and source ID. Flags shown as text.
- Below the table, **Differentiators** - three to six bullets on what
  actually differs (for example, by-right versus discretionary approval,
  likely CEQA document, stormwater program, Caltrans involvement, number
  of `Not found` items, published review times). Each bullet cites
  source IDs.
- Do not score or rank jurisdictions numerically. If the user asks for a
  recommendation, give one as an Inference, state what it rests on, and
  list what would change it.

## Proposal summary template

Title: `AHJ screening and proposal summary - [project] - [date]`.

1. **Purpose and status** - one paragraph. Must include: "This is a
   screening aid for proposal development, not an entitlement
   determination. Requirements must be confirmed with the AHJ."
2. **Project inputs** - table of `ahj_screening.inputs` with values and
   who supplied them.
3. **Scope assumptions** - numbered list the proposal can carry, each
   tied to a screening row, for example "Assumes design review at staff
   level per [S-02]". Mark each as Fact (cited), Inference or Assumption.
4. **Permits and approvals likely needed** - table: approval, agency,
   result, trigger basis, source ID, typical submittal items (only if a
   cited checklist lists them).
5. **Studies and reports likely needed** - table: study, driver,
   source ID.
6. **Schedule risks** - hearings, discretionary review, environmental
   review level, Caltrans review, seasonal grading limits, conflicting or
   stale sources. Show durations only from published agency sources.
7. **Fees to confirm** - fee categories with the fee schedule source and
   effective date; amounts only if quoted from that schedule.
8. **Open questions for the AHJ** - the pre-application meeting agenda,
   built from every `Not found`, `Possibly required` and conflict flag.
9. **Exclusions and limits** - categories not screened, jurisdictions
   not compared, and that the summary is not legal advice.
10. **Sources** - the source register.

Footer: `Screening aid - not an entitlement determination. Confirm with
the AHJ. Draft for professional review - not a professional
determination.`

### Owner variant

For OWNER profiles, retitle section 3 as *Site and scope assumptions for
the capital request*, add a row per item routed under
`ahj_screening.owner_flags` with the receiving function, and phrase
section 8 as questions for the consultant of record and the AHJ.

## Printing

The Word summary and the app's print view use the same section order.
Print includes the inputs, results per jurisdiction, comparison,
summary and the full source register with access dates.
