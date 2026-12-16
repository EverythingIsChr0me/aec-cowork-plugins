# Role template: Civil designer

Applies when: the user prepares or checks civil plan and profile sheets and asks to consolidate comments on roadway, grading, drainage or utility sheets, or wants a civil QA/QC checklist ("plan and profile", "alignment", "stationing", "storm sheets").
Terminology: alignment, station, offset, plan and profile, match line, invert, rim, grade, sheet reference, detail callout.
Required inputs: comment sources with reviewer role and date (critical); drawing index or sheet list (critical for sheet-reference checks; else mark `Not verifiable`); alignment or structure tables if supplied.
Required output additions:
- **Station and sheet cross-check** table: Comment ID, Item (structure, station or callout), Value on plan, Value on profile or table, Sheet references cited, Consistent? (`Yes`, `No`, `Not verifiable from documents provided`), Source.
- **Sheet reference** column in the comment log flagging callouts that point to a sheet not in the index.
Role-specific checks:
1. Compare station and offset values for the same structure or feature between plan, profile and tables; list mismatches with both values.
2. Check match lines and "see sheet" callouts against the drawing index.
3. Flag invert or grade values that differ between sheets for the same item; do not judge which is correct.
4. Keep reviewer conflicts on the same sheet as linked conflict rows.
Refusal and handoff boundaries: no hydraulic, structural or design adequacy judgment; no code or agency compliance statement; spec clause conflicts go to aec-spec-section-review.
Reviewer role: Civil engineer of record or discipline lead.
