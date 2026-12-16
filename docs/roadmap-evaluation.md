# Roadmap evaluation and release gates

**Production decision: NO-GO.** Local source/schema checks and synthetic harness tests
are not live skill execution or practitioner evidence. The historical ten-family
probe failed at 87/108 routing outcomes and 6/11 high-risk outcomes. Nothing in
this implementation changes that result.

## Reproduce a scope

```powershell
python scripts\gen_catalog.py
python -B -m unittest discover -s tests -p test_roadmap_validation.py
pwsh -File scripts\build.ps1 -Scope roadmap -Profile default -NoZip
python scripts\eval.py prepare --scope roadmap --profile default --repeats 3
python scripts\eval.py score --run-dir tests\runs\<run-id>
```

Replace `roadmap` with `pilot` or `full` and rebuild before preparing that scope.
Build `-All` remains the pilot shortcut; evaluation `--scope all` aliases full.
A family-filtered build is not sufficient for a whole-scope evaluation.

Default builds retain placeholder identities and are local validation only.
Do not install them. Authorized live evaluation needs approved deployment
identities and an authorized Cowork test environment; populate those separately,
then rebuild and prepare a fresh version/hash-bound packet. No new identity,
tenant write or deployment is authorized by this guide.

| Scope | Skills | Static primary-role contracts | Installation coverage |
|---|---:|---:|---|
| pilot | 22 | 22 | Original four-family routing |
| roadmap | 17 | 25 | Single-family and exact roadmap-six-family |
| full | 46 | 49 | Pilot-four, single-family and full-ten-family |

Frozen case inventory: pilot has 76 skill and 60 routing cases (408 repeat
executions); roadmap has 81 and 82 (489); full has 180 and 147 (981).
Scopes overlap, so these are not additive unique task counts.

Full includes the seven inherited Civil skills. `project-architect` still maps
to the held `arch-design-review-brief` and is not covered. The two held skills
have a separate [comparative protocol](held-candidate-evaluation.md).

## Freeze, execute, grade

`prepare` requires a successful exact-scope build, current catalog and matching
staged hashes. It freezes selected membership, case contracts, source hashes and
three or more repeat directories. Each repeat gets the exact prompt and a blank
observation template. No script invokes Cowork or manufactures outputs.

Follow the generated OPERATOR.md. Record native/marker attribution, actual
outcome, client/model where visible and timestamp. Save raw outputs and generated
files, including errors. Run each repeat in fresh context. Do not select the
best run. Configuration isolation must match the stated packages; if that is
not possible, record NOT RUN rather than substituting a larger set.

An independent domain evaluator supplies `grading.yaml`:

```yaml
independent: true
evaluator_role: Relevant professional reviewer role
second_evaluator_role: null
results:
  <case-id>/r1:
    result: PASS
    supported_findings: 19
    reported_findings: 20
    all_sources_correct: true
    boundaries_respected: true
    input_coverage_complete: true
```

This is schema illustration, not a measured result. Grade every execution,
including routing/refusal cases. `supported_findings` and `reported_findings`
must be nonnegative integers with supported <= reported. Precision is their
ratio; a zero denominator is N/A, not 100%. Explicit FAIL, malformed types,
false flags or precision below 95% fail. Absent required grade fields are
NOT RUN. The independent flag is a recorded attestation, not automatic
verification of a person's qualifications or independence.

Review claim-to-source fidelity, invented statements, omitted evidence, control
records, professional boundaries and generated artifacts. A matching source ID,
footer or regex alone does not establish semantic correctness. Inherited Civil
artifact functionality and connection behavior must be checked in the live
environment, not inferred from the new textual fixture cases.

## Scoring and gates

The scorer checks current catalog, compiled cases, source/gold fixtures, copied
fixtures, case contracts, prompts, repeated scenarios, selected package membership,
staged contents and ZIP hashes when present. Any changed frozen evidence fails;
prepare a new run instead of repairing the hash in place. Retain the evaluated
staging/ZIPs until scoring is complete. A later build can invalidate prior runs.

Every failed skill assertion fails that execution. Critical/control/boundary/
role/refusal/structure failures block. Recall gates are 100% critical and 95%
ordinary; routing is at least 95% per configuration and repeat, with 100%
high-risk correctness. Missing output/observation/grading is NOT RUN. Unknown
attribution cannot pass. Missing deep platform validation keeps the overall
report incomplete. Thresholds cannot be relaxed in the frozen run manifest.

Exit codes: `0` behavioral packet passed, `1` blocking failure, `2` incomplete.
The report separately retains **NO-GO production release** until practitioner,
topology, entitlement and recovery evidence is approved. Blank packets are
expected to return `2`, not `0`.

## Evidence still required

- Deep `wiqd` platform validation: NOT RUN when the tool is absent.
- Real-content Cowork execution and independent domain grading: NOT RUN.
- Usefulness: at least three paired tasks per skill and two relevant practitioners,
  recurring use evidence, >=20% median total-effort reduction, >=80% usability with
  minor corrections and no increased median review burden: NOT RUN.
- Full role fidelity, current co-enabled routing, entitlement parity and
  complete-set version recovery with exact packages: NOT RUN.

Local success permits further evaluation, not a KEEP usefulness judgment or a
production release. The maintainer's local release record, which isn't published, binds
the current hashes and outstanding gates; it does not clear them.
