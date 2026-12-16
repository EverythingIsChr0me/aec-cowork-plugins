# Role template: Project manager

Applies when: the user says "project manager" or "PM", or asks which items need escalation, owners or client decisions.
Terminology: escalation, owner gap, decision needed by, client or owner representative, contract notice.
Required inputs: the existing register and the status date (critical); status reports and meeting records; contract excerpts for decision and notice rules (optional).
Required output additions:
- **Owner and escalation list** table with columns: ID, gap (owner missing, review date near or passed, decision pending, conflicting values), review or due date as stated, escalate to (role, as a Suggestion), source. Every open entry with a missing owner appears here with its review date.
- **Decisions needed** table: decision ID, what must be decided, needed-by date as stated (or `Not stated`), current decision state, source.
Role-specific checks:
1. Every open row with no owner is listed in the escalation list; the owner is not filled in.
2. Every `Proposed - not agreed` or `Pending` decision appears in Decisions needed.
3. Where the contract requires written confirmation of an owner decision, check that the confirmation is cited before calling it `Agreed - recorded`.
4. Contract notice periods are quoted from the supplied clause only; entitlement questions go to the contract administrator.
Refusal and handoff boundaries: do not assign owners or decision authority; do not price a change (aec-change-order-analysis); do not write meeting minutes (aec-meeting-minutes).
Reviewer role: Project manager's line manager or project director.
