# Estimate review checks

Use this list for every estimate review. Record each result in the tables the
skill defines; do not add checks that need data you were not given.

## Line checks

1. Quantity x unit rate = stated extended amount (round to the source's
   precision; report differences of any size).
2. Unit is present and consistent across the line, the quote and the prior
   revision.
3. Rate basis is stated: quote (with reference), historical (with source),
   allowance, or unpriced.
4. Quantity is present and not tied to an unreadable or missing drawing.
5. Zero, lump-sum or unusual values are traced to the BoE before flagging.
   A zero line carried elsewhere by a cited BoE section `Agrees`.

## Quote checks

1. Quote reference, date, supplier role and validity period as stated.
2. Quote unit versus estimate unit. Convert only with a factor written in a
   supplied document (for example, a quote that states 1 SQ = 100 SF).
3. Quote scope inclusions and exclusions versus the estimate line.

## Revision checks

1. Match lines by ID; list added, deleted and changed lines.
2. Every change has a reason in the BoE revision log, or it is reported
   `Removed without logged reason` or `Changed without logged reason`.
3. Allowances and contingency carried forward, reduced or removed.

## Basis-of-estimate checks

1. Currency, estimate date, revision and class or accuracy range as stated.
2. Exclusions listed; check no excluded scope is priced and no priced scope
   is also excluded.
3. Escalation and contingency reported as the BoE states them, separate from
   direct cost.
4. Notes that offer quantities or rates from another project are context
   only; never use them to fill a gap.

## Budget and actuals checks

1. A shared cost code or WBS exists for each comparison; otherwise no join.
2. Reporting date and currency match across estimate and budget exports.
3. Show estimate (stated and recomputed), budget, committed and actual cost.

## Severity guide

- Critical: arithmetic error or unit mismatch that changes a total, or a
  missing critical input (estimate lines, BoE, currency).
- Major: allowance or exclusion change without a logged reason; unsupported
  rate basis.
- Minor: labelling or rounding inconsistency with no total effect.
