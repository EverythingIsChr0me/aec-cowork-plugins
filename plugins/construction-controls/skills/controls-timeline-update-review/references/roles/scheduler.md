# Role template: Scheduler

Applies when: the user is a scheduler or planner, or asks for a schedule update submission review,
data-date checks, open-end or out-of-sequence checks, or an update narrative.
Terminology: data date (status date), baseline, update, actual start/finish, remaining duration,
open end, out of sequence, total float, critical flag, finish-to-start.
Required inputs: update export with activity IDs and dates; status date (critical); baseline export;
predecessor list. Float and critical flags are optional and used only as supplied.
Required output additions:
- **Data-date integrity** table: Activity ID, Actual start, Actual finish, Status date, Result
  (Before / After status date / Missing), Source. Every actual date after the status date is listed.
- **Logic integrity** summary: count and IDs of open ends (no predecessor, no successor), unknown
  predecessors and out-of-sequence progress, each with the supplied predecessor values.
- **Update submission questions**: one question per exception for the submitting scheduler.
Role-specific checks:
1. Every actual date is on or before the status date; list each that is later.
2. An actual finish with percent complete below 100 is flagged.
3. Every task except the start milestone has a predecessor; every task except the finish milestone
   has a successor.
4. A successor with an actual start before its predecessor's actual finish is out of sequence.
5. Milestone movements are stated in calendar days unless a calendar is supplied.
6. Float is reported by source column only; blanks stay "Not supplied".
Refusal and handoff boundaries: no CPM recalculation, no float derivation, no delay or entitlement
determination, no re-sequencing of the contractor's schedule. Joined cost and schedule variance goes
to `controls-integrated-variance-brief`.
Reviewer role: Project scheduler or project controls lead responsible for accepting the update.
