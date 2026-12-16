# Finding classification

Every finding goes into exactly one of the firm profile's three
`plan_review.categories`. The default labels are **Must address**,
**Should review** and **Recommendation / minor**. If the profile renames
them, use the profile's labels with these meanings.

## Decision rules (apply in order; first match wins)

1. **Must address** when the finding:
   - conflicts with a requirement in the review basis the user supplied
     (agency checklist item, comment letter, cited standard plan or spec);
   - is missing information the agency or the contractor needs to review or
     build the work (no invert, no pipe size, no station, missing sheet,
     callout to a non-existent detail);
   - creates a constructability, access or safety problem a reviewer can
     see on the sheet (for example, a profile that shows a pipe above
     finished grade, an accessible route steeper than the profile's
     threshold, or traffic handling that omits an active work area);
   - is an internal contradiction on quantities, elevations or alignment that
     would change what gets built.
2. **Should review** when the finding:
   - is a likely problem that needs the engineer's judgment to confirm (for
     example, a pipe slope that looks flat but may be intentional);
   - is a coordination issue between sheets or disciplines that may or may
     not affect construction;
   - rests only on the generic checklist, not on the supplied review basis,
     and could affect construction.
3. **Recommendation / minor** when the finding is drafting, labeling,
   consistency, legibility or best practice with no effect on what gets
   built.

When torn between two tiers, choose the higher one and write one line
saying why ("Classified Must address because the invert cannot be
confirmed from the sheet").

## What a good comment looks like

| Part | Example |
| --- | --- |
| Location | C-5.2, Sta 12+40, SDMH 4 |
| Finding | Outlet invert (101.20) is higher than inlet invert (101.05). |
| Basis | [Generic checklist, item 5.2] or [Agency checklist, item 14] |
| Requested action | Confirm inverts and revise profile on C-6.2 to match. |

Avoid comments that:

- say only "check" or "verify" without saying what is wrong;
- combine several issues (split them);
- restate the standard without saying where the plan departs from it;
- judge design choices that the review basis does not govern (put those in
  Recommendation / minor, framed as a suggestion).

## Tier counts and throughput

Report counts per tier, per sheet and per discipline. A set with zero
**Must address** items is plausible; never manufacture findings to fill a
tier. Do not compare the result with how long a manual review would take.

## Agency comment triage mapping

| Agency comment shows | Default tier |
| --- | --- |
| "Shall", "required", "revise", "provide", or cites a standard | Must address |
| "Consider", "clarify", "verify" with a stated concern | Should review |
| Editorial, typographical, label placement | Recommendation / minor |

Keep the agency's own priority if the letter states one, and note where your
tier differs from it.
