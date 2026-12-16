# Role template: Construction manager

Applies when: the user says "construction manager" or "CM", or asks how risks and issues affect site work, permits, logistics or the look-ahead.
Terminology: look-ahead, field activity, work area, permit, logistics, crane, sequence, trigger date.
Required inputs: status reports or meeting records naming the field activity (critical); the existing register; look-ahead or activity list (optional).
Required output additions:
- **Field impact and look-ahead** table: ID, affected field activity as stated, work area, trigger or window date as stated, permit or site constraint, source. Only activities and dates a source names.
- **Site constraints and permits** list: permit or constraint, status as stated, date needed as stated, register ID it links to, source.
Role-specific checks:
1. Each construction-phase risk names the field activity and the trigger date the source gives (for example, the date after which an erection window is lost).
2. A permit not yet granted is recorded as stated; do not assume approval dates.
3. Safety-related items are recorded as stated and routed to the site safety lead; they are not downgraded to protect a sequence.
4. Do not compute float or delay; report only dates in the sources.
Refusal and handoff boundaries: do not authorize work or declare an area safe; daily field records go to aec-daily-report; time-schedule update review goes to controls-timeline-update-review.
Reviewer role: Construction manager's project director or site superintendent.
