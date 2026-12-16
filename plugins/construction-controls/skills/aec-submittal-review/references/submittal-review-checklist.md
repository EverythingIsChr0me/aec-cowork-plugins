# Submittal review checklist and templates

## Checklist (every submittal review must pass)

- [ ] Submittal number follows the firm profile `numbering.submittal`
      pattern or is left as `TBD`.
- [ ] The governing spec section(s) and any modifying addenda, ASIs or RFIs
      are listed under *Sources reviewed*.
- [ ] Every Part 1 required submittal item appears in the completeness check.
- [ ] One requirement per row. Each row has a spec citation (section and
      paragraph, or sheet and schedule) and a submittal citation (page or
      sheet), or the citation reads `Not shown in submittal`.
- [ ] Referenced standards are quoted exactly as the spec cites them. No
      standard, edition, clause or test method is added from memory.
- [ ] Results use only `Complies`, `Deviates`, `Not shown` or `Unclear`.
- [ ] No statement that a product, standard or method is "equivalent",
      "equal", "code compliant" or "approved".
- [ ] Multi-option cut sheets: only clearly marked selections are treated as
      submitted.
- [ ] Declared deviations and possible substitutions are listed separately
      from deviations found in review.
- [ ] The recommended action code exists in the firm profile's
      `submittal_action_codes`, is labeled a recommendation, and cites the
      driving row IDs.
- [ ] Engineering judgments (capacity, ratings, fire or life safety
      performance, equivalence) are routed to the named responsible party.
- [ ] For a resubmittal, every prior comment is shown as addressed, partly
      addressed or not addressed.
- [ ] Open questions / assumptions section is present.

## Result definitions

| Result | Use when |
| --- | --- |
| Complies | The submittal clearly shows a value, product or document that matches the cited requirement. |
| Deviates | The submittal clearly shows something different from the requirement (lower rating, different material, different standard or method, wrong finish, excluded item). |
| Not shown | The requirement applies, but the submittal does not address it. |
| Unclear | The submittal shows something related but it cannot be matched with confidence (unmarked options, illegible data, different units or test basis, conflicting pages, requirement itself ambiguous). |

If a requirement is ambiguous or the documents conflict, mark `Unclear`,
quote both sources, and suggest an RFI (point to aec-rfi-assistant).

## Mapping results to an action code

Match by the **meaning** of each code in the firm profile, not by its letter.
Profiles differ. Typical mapping:

| Pattern of results | Recommend the code whose meaning is closest to |
| --- | --- |
| All rows `Complies`; package complete | No exceptions taken |
| Minor deviations or omissions that a note on the review can correct, with no impact on design intent | Make corrections noted / exceptions noted |
| Any major deviation, missing required item, `Not shown` on a key requirement, or an incomplete package | Revise and resubmit |
| Wrong product or section, an unrequested substitution, or a fundamental mismatch with design intent | Rejected |
| Informational submittal the spec lists for record only | For record only / no action required |
| Owner profile: any row that may affect a GMP area or qualified system, where the profile defines a Quality hold code | Hold for Quality review, in addition to the technical recommendation |

When results are mixed, the most restrictive row usually drives the
recommendation. Say which rows drive it. Give a confidence level (High /
Medium / Low) per output-conventions.

## Writing review comments

- One issue per comment. Tie it to a row ID.
- Cite the requirement: `[Spec section, para.]` or `[Sheet, schedule]`.
- Say what is needed: provide data, correct a value, mark the selected
  option, confirm a rating, or explain a deviation.
- Neutral wording. No blame, no design direction beyond the documents.
- Where judgment is required: "Design professional of record to confirm
  [specific question]."
- Do not expand the contractor's responsibilities or relieve them of any;
  if the supplied contract defines the review's scope, quote it.

## Templates

### Review summary

```
Submittal review - [project] - [date]

Submittal no.:      [per numbering pattern, or TBD]
Spec section(s):    [as cited in the submittal and spec]
Submittal type:     [Product data / Shop drawings / Samples / Certificates /
                     Test reports / Calculations / Other]
Revision:           [0, 1, 2 ...]
Products / items:   [manufacturer and model as submitted]
Reviewer role:      [design professional / contractor pre-review / owner]

Results:            [n] Complies, [n] Deviates, [n] Not shown, [n] Unclear
Package completeness: [Complete / Incomplete - list missing items]

Recommended action (for reviewer decision): [code - meaning from profile]
Rationale:          [two to four lines naming the driving row IDs]
Confidence:         [High / Medium / Low]
Quality review:     [Owner profiles only - Flag for Quality review: Yes/No,
                     with row IDs]
```

### Compliance table header

```
| ID | Requirement | Spec citation | Submitted value | Submittal citation | Result | Severity | Note |
| --- | --- | --- | --- | --- | --- | --- | --- |
```

### Resubmittal tracking

```
| Prior comment no. | Prior comment (summary) | Addressed? (Yes / Partly / No) | Where (submittal citation) | Note |
| --- | --- | --- | --- | --- |
```

### Reviewer checklist (append to the deliverable)

```
- [ ] Recommended action confirmed or changed by the responsible reviewer
- [ ] Engineering judgments confirmed by the responsible design professional
- [ ] Quality review requested where flagged (owner profiles)
- [ ] Comments transmitted and the submittal register updated
```
