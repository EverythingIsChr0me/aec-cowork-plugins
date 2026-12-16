# Held candidate comparison protocol

Status: **NOT RUN. Both candidates remain HOLD / NO-GO for standalone investment.**
The proposed contracts in `tests/experiments/held-candidates.yaml` are evaluation
instructions, not deployable skills. Do not copy them into package folders.
All six tasks use synthetic evidence. Freeze their file hash before any trial.

## Participants and arms

For each candidate, recruit at least two relevant practitioners who are not
the sole skill author: structural/interface reviewers for
`struct-interface-review`, and project architects/client-design reviewers for
`arch-design-review-brief`. Each completes the three distinct tasks for that
candidate under both arms:

1. Current/GO workflows listed in the task, with their normal supplied-evidence
   boundaries. Capture baseline task effort and source-grounded output.
2. The same evidence and task plus the proposed output contract, supplied as
   an evaluation-only instruction in a fresh conversation.

Counterbalance the order: one practitioner starts with arm 1, the other with
arm 2; reverse order on the next task. Retain all attempts. Do not replace
failed attempts or relax expectations after observing results. Give an
independent domain evaluator anonymized outputs and the frozen expectations.

## Measures

Record per task/arm: candidate and task ID, anonymized reviewer role, order,
model/client, input and instruction hashes, raw output, source-correct
findings/total findings, critical omissions, unsupported statements, route
ambiguity, preparation effort, generation/interaction effort, review effort,
correction effort, total effort and usable-with-minor-corrections yes/no.
Missing measurements remain NOT RUN, not zero. Capture artifacts alongside
the textual reply; a fluent summary does not prove a deliverable works.

Total effort includes preparation through final corrections. For each
practitioner/task pair, reduction is `(baseline total - candidate total) /
baseline total`; a zero baseline is not a valid percentage denominator.
Use the median paired reduction, not a ratio of unpaired population means.
Also record whether the practitioner performs this task recurrently and what
distinct output they would use that the baseline did not supply.

## Decision

Standalone KEEP requires distinct role-owned value, three paired tasks with
two practitioners, documented recurring use, at least 20% median total-effort
reduction, at least 80% minor-correction usability, no increased median review
burden, critical recall 100%, ordinary recall/precision at least 95%, and no
invented facts or unsafe/privacy outcome. These are frozen gates, not results.

If evidence is incomplete or results are inconclusive, DEFER. If the current
workflows perform equally well with no distinct useful deliverable, present
the evidence and a possible MERGE recommendation to the user. Never execute
a merger, alias, deletion or role reassignment automatically. In particular,
the project-architect primary mapping stays pending. A KEEP decision permits
implementation under the existing candidate ID, not production release.
