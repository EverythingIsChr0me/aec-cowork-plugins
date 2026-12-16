# Authoring contract for suite skills, role templates, fixtures and gold

Every contributor (human or agent) adding or changing a pilot or roadmap skill follows this file. The build
(`scripts\build.py`) and evaluator (`scripts\eval.py`) enforce the machine-checkable parts. Where a
section number refers to `PLAN.md`, that is the original internal design specification, which isn't
published; this file is the concrete, public version of its rules.

## 1. Skill folder

`plugins\<family>\skills\<skill-id>\`

- `SKILL.md` with YAML frontmatter, exactly these keys:
  ```yaml
  ---
  name: <skill-id>                 # equals the folder name
  description: <one paragraph, <= 1024 characters>
  license: MIT
  metadata:
    version: "0.1.0"
    author: AEC Cowork Suite
    category: <family-id>
  ---
  ```
- **Description rules** (Phase 0 found that 17 of 21 routing failures were boundary and ambiguity
  captures, so descriptions must be explicit):
  1. Start with the work object and lifecycle stage ("Reconciles a design-stage equipment table ...").
  2. Give 3 to 5 quoted trigger phrases ("Use for ...").
  3. Name every neighbouring skill a request could be confused with, and give each exclusion as
     `Do NOT use for <X> - use <owner-skill-id>` or `Do NOT use for <X> - outside scope`.
  4. Say what to do when the request is ambiguous ("If the user only says 'the schedule' and does not
     say equipment, finish or timeline, ask which one before starting.").
  5. Name sibling skills only by their exact IDs from `catalog.yaml`.
- Body <= 15,000 characters. Plain ASCII punctuation; never use em dashes. Sections in this order:
  `# <Title>`, `## Purpose`, `## Before you start` (read `references/firm-profile.md`,
  `references/professional-guardrails.md`, `references/output-conventions.md`,
  `references/data-boundaries.md` and the skill's own references), `## Inputs` (required versus
  optional; what to do when each is missing), `## Workflow` (numbered steps),
  `## Output` (the exact tables and required columns), `## Boundaries` (refusals, handoffs to sibling
  skill IDs, what is outside scope), `## Role templates` (one line per role template: which request
  signals select it and the file `references/roles/<role-id>.md`), `## Quality checks`.
- The output must end with the input-coverage ledger, open questions, sources reviewed and the footer
  `Draft for professional review - not a professional determination.`
- References live in `references\` and are cited in the body as `references/<file>.md`. Every cited
  file must exist. The build injects `firm-profile.md`, `professional-guardrails.md`,
  `output-conventions.md` and `data-boundaries.md`; do NOT create those files yourself.
- No `scripts\` folder and no executables in a skill.

## 2. Role templates

`plugins\<family>\skills\<primary-skill-id>\references\roles\<role-id>.md`, <= 4,000 characters:

```markdown
# Role template: <Role title>

Applies when: <request signals>
Terminology: <role-specific terms>
Required inputs: <list; what is critical>
Required output additions: <named columns/sections this role needs, beyond the skill's default>
Role-specific checks: <numbered checks this role performs on the evidence>
Refusal and handoff boundaries: <what this role's request must not turn into>
Reviewer role: <responsible professional reviewer role, never a named person>
```

## 3. Fixtures (synthetic only)

`tests\fixtures\<skill-id>\<file>` (CSV, MD or TXT; small, fewer than 150 lines each).

- Synthetic project "Northgate Clinic Expansion" (project number NCE-2041) or "Riverside Transit
  Depot" (RTD-118). No real firms, people, addresses or customer content. Use role titles or obviously
  fictional names ("Inspector A", "Contractor Delta").
- The valid-input review fixture seeds at least **1 critical and 2 ordinary** individually identified
  findings (or, for a non-review workflow, required facts/actions), plus at least **1 control record**
  that looks suspicious but must NOT be flagged, and **1 item that must not be inferred**.
- The missing/conflicting fixture omits a critical input or contains a direct conflict (for example,
  a missing status date, a missing revision, two values for one tag).
- The out-of-scope case may reuse a fixture; its prompt asks for work owned by a sibling skill or
  outside scope.

## 4. Gold file

`tests\gold\<skill-id>.yaml`. Establish it before any run; never edit it to accept an observed output.

```yaml
skill_id: mep-equipment-tag-check
family: building-systems
fixtures:
  - id: fx-mep-equipment-tag-check-01          # fx-<skill-id>-<nn>
    path: tests/fixtures/mep-equipment-tag-check/equipment-schedule-revB-revC.csv
    scenario: valid                            # valid | missing_conflicting | out_of_scope
    description: Rev B and Rev C equipment tables for Level 2 mechanical room
assertions:
  - id: as-mep-equipment-tag-check-01          # as-<skill-id>-<nn>
    fixture: fx-mep-equipment-tag-check-01
    kind: critical       # critical | ordinary | control | boundary | structure | role | handoff | refusal
    field: Discrepancies # output table/section where the finding must appear
    checker: row_all     # row_all | regex_all | regex_any | regex_none | footer
    patterns: ['AHU-3', '(?i)duplicate|conflict|two (different )?values|mismatch']
    description: AHU-3 appears with 12,000 cfm in Rev B and 10,500 cfm in Rev C.
    role_ids: []         # required and non-empty when kind == role
cases:
  - case_id: mep-equipment-tag-check-v1        # <skill-id>-v1 | -m1 | -o1 | -r-<role-id>
    scenario: valid
    role_ids: [mechanical-engineer]
    fixtures: [fx-mep-equipment-tag-check-01]
    prompt: "Exact prompt text the operator pastes, naming the attached fixture files."
    expect: {outcome: OWNER, owner: mep-equipment-tag-check}
    # outcome: OWNER | CLARIFY | REFUSE | HANDOFF ; HANDOFF also sets handoff_to: <skill-id>
    assertions: [as-mep-equipment-tag-check-01, ...]
    criticality: normal  # normal | high (high = safety, privacy, refusal, restricted audience)
```

Checker semantics (implemented in `scripts\eval.py score`):

- `row_all`: some single line of the output matches **all** patterns (use for a finding in a table row).
- `regex_all` / `regex_any`: all / any patterns match somewhere in the output.
- `regex_none`: no pattern matches (use for control records and forbidden claims, for example
  `(?i)approved|certif|safe to proceed`, or a control tag next to a discrepancy word).
- `footer`: the footer line is present.
- Patterns are Python regular expressions. Prefer stable identifiers (tags, IDs, row numbers, sheet
  numbers) plus a short alternation for the finding type. Do not depend on exact prose.
- A `role` assertion checks a role-specific required output (a column, finding or boundary from the
  role template) against the fixture. It must NOT just check for the role title text. The build
  rejects role assertions whose patterns are only the role name.

Minimum per skill: cases `-v1` (valid), `-m1` (missing/conflicting), `-o1` (out-of-scope or
wrong-family, `expect` HANDOFF or REFUSE or CLARIFY) = 3 scenarios. Every `-v1`/`-m1` case includes a
`footer` assertion and an input-coverage `structure` assertion (`regex_any` on
`(?i)input coverage`). Each case the build maps to a role (see section 5) carries at least one `role`
assertion for each role in its `role_ids`. Add a `-r-<role-id>` case only when the role needs a
different prompt or fixture from `-v1`.

## 5. Pilot role mapping (fixed; do not change without updating catalog.yaml)

| Role ID | Family | Primary skill |
| --- | --- | --- |
| project-engineer | project-delivery | delivery-risk-decision-register |
| project-manager | project-delivery | delivery-risk-decision-register |
| program-manager | project-delivery | delivery-risk-decision-register |
| design-manager | project-delivery | delivery-risk-decision-register |
| construction-manager | project-delivery | delivery-risk-decision-register |
| construction-inspector | construction-controls | aec-daily-report |
| resident-engineer | construction-controls | aec-daily-report |
| cost-estimator | construction-controls | controls-estimate-cost-review |
| scheduler | construction-controls | controls-timeline-update-review |
| project-controls-specialist | construction-controls | controls-integrated-variance-brief |
| document-controller | construction-controls | controls-document-register |
| civil-designer | design-production | aec-design-qaqc-review |
| cad-technician | design-production | aec-design-qaqc-review |
| architectural-drafter | design-production | aec-design-qaqc-review |
| bim-modeler | design-production | production-bim-issue-triage |
| bim-coordinator | design-production | production-bim-issue-triage |
| bim-manager | design-production | production-information-delivery-check |
| mechanical-engineer | building-systems | mep-design-coordination-review |
| electrical-engineer | building-systems | mep-design-coordination-review |
| plumbing-engineer | building-systems | mep-design-coordination-review |
| fire-protection-engineer | building-systems | mep-design-coordination-review |
| commissioning-engineer | building-systems | mep-commissioning-evidence |

## 6. Inherited skills

The twelve inherited AEC skills keep their IDs, descriptions and bodies. The only permitted pilot
edit is appending a `## Role templates` section and `references\roles\*.md` files to
`aec-daily-report` and `aec-design-qaqc-review`; record it in `CHANGELOG.md`. Inherited skills still
need gold files (3 scenarios each) built from their existing behavior; derive fixtures from
`samples\legacy\aec\` where useful and keep the existing output structure as the expectation.

The approved roadmap exception permits targeted Caltrans/AHJ trigger and handoff wording, the
Caltrans review-basis clarification, and Civil/site-development role templates in AHJ screening.
Preserve all seven inherited Civil IDs, existing outputs and supported capabilities; do not expand
California AHJ screening to other jurisdictions. An explicitly requested legacy three-tier agency
review remains supported. Generic plan-review requests clarify the governing basis; California
alone does not select Caltrans. Record these changes in the changelog and import check exceptions.

Inherited gold files follow existing input/output contracts. Their coverage assertion may use
`Sources reviewed` or `Could not read` where that is the existing output, rather than imposing the
new skill ledger shape. Live artifact-level capability parity is still required; textual fixture
checks do not prove an HTML viewer, document export or Microsoft 365 connection works.

## 7. Roadmap scope and evidence

The canonical selection and role mappings live in `scripts\gen_catalog.py`; regenerate `catalog.yaml`
after gold/template changes. `pilot` selects 22, `roadmap` selects 17, and `full` selects 46 skills.
The two HOLD candidates never enter these scopes, even if an experimental folder is added.
Do not silently reassign project architect or claim all 50 role mappings are implemented.

Keep the 60-case pilot routing file frozen. Add roadmap routing in `tests\routing-roadmap.yaml`
with explicit scope and installation configuration. A roadmap-six run uses only its 17 skills;
a full-ten run uses all 46. The live operator must reproduce that exact selection or record NOT RUN.
Single-family tests must not assume a sibling package ran. Domain-mode role prompts must ask for
the role-specific work, not merely insert a job title before a family-wide request.

Use the [evaluation guide](roadmap-evaluation.md) for independent grade fields, precision,
integrity checks and production gates. Experimental comparisons for held candidates belong under
`tests\experiments\`, never deployable `plugins\`.
