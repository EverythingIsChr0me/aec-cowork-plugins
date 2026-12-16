# After-action review template and checklist

## Checklist (every after-action review must pass)

- [ ] Scope, period, records reviewed (with counts) and limits are stated.
- [ ] Planned and actual values appear only where the records give both;
      every value is cited. No computed variances from unstated numbers.
- [ ] Every finding has evidence and a citation, and is labeled Fact (cited)
      or Inference, with a confidence level.
- [ ] Root causes stop at something the organization can change (process,
      tool, contract term, resource, communication path), not at a person.
- [ ] Each recommendation links to findings and has an owner role, priority,
      a way to embed it and a success measure.
- [ ] No individual is named negatively. Survey quotes are anonymized and
      free of identifying detail.
- [ ] Contract, legal or entitlement matters are routed to contract counsel
      or the contract administrator, not concluded.
- [ ] Open questions / assumptions, Sources reviewed and footer present.

## Blameless language

| Avoid | Write instead |
| --- | --- |
| The PM failed to track submittals | Submittal tracking relied on a manual log that was not reviewed weekly; 9 of 31 submittals were late [Submittal log] |
| The engineer made mistakes in the ductwork | 12 RFIs concerned duct routing conflicts at Level 3 [RFI log]; no clash check was recorded before issue [Inference from minutes] |
| The sub was lazy on punch | Punch closure rate slowed after the trade demobilized [Punch log dates] |
| The owner kept changing their mind | 7 changes were logged as owner-requested scope changes after design development [Change log] |

## Fishbone categories (AEC)

Use the categories that apply; do not force entries into every one.

| Category | Typical questions |
| --- | --- |
| People and organization | Roles clear? Staffing and continuity? Decision authority? Handoffs? |
| Process and procedures | Was there a defined process? Was it followed? Did it fit this project? |
| Documents and information | Were requirements, drawings and specs complete and coordinated in time? |
| Contract and commercial | Did the delivery model, scope split or terms create the issue or slow it? |
| Tools and technology | Did logs, models or platforms help or hinder? |
| Communication and coordination | Were the right parties in the room? Were decisions recorded and shared? |
| Schedule and sequencing | Were durations, lead times and review periods realistic? |
| External and site conditions | Weather, existing conditions, authorities, supply chain, operations. |

## 5-whys format

```
Issue: [one sentence, with impact and citation]
Why 1: [cause] - [Fact (cited) / Inference]
Why 2: [cause] - [...]
Why 3: [cause] - [...]
(stop when the cause is something the organization can change; 3-5 levels)
Root cause: [systemic cause]
Confidence: [High / Medium / Low]
```

## Ways to embed a recommendation

| Mechanism | Example |
| --- | --- |
| Standard procedure | Add a pre-issue coordination check to the design QA/QC procedure |
| Template or checklist | Add a lead-time column and review-period check to the submittal schedule template |
| Contract language | Ask contract counsel to draft a clearer closeout deliverables clause |
| Gate or approval criterion | Add "commissioning plan approved" to the construction-documents gate checklist |
| Training | Short session for project teams on the change notice process |
| Resourcing | Assign a dedicated closeout coordinator from substantial completion minus 90 days |
| Tool or data | Track RFI cause categories in the log so patterns are visible during the project |

## Report template

```
AFTER-ACTION REVIEW (DRAFT) - [Project], [Phase]
Date: [YYYY-MM-DD]   Prepared by: [role]   Audience: [ ]

Summary
[3-6 lines: headline lessons; decisions or actions needed.]

1. Scope and sources
[Period; records reviewed with counts; what was not available.]

2. Project snapshot
| Metric | Planned | Actual | Variance as stated | Source |

3. What worked
| ID | Finding | Evidence | Fact or inference | Confidence | Source |

4. What did not work
| ID | Finding | Impact | Evidence | Fact or inference | Confidence | Source |

5. Root cause analysis
[5-whys chain or fishbone table per major issue]
| Category | Contributing cause | Evidence | Fact or inference | Source |

6. Recommendations
| ID | Recommendation | Addresses findings | Owner (role) | Priority | How to embed | Success measure | Target date |

7. Survey and interview themes (if supplied)
| Theme | Count | Representative comment (anonymized) | Source |

Open questions / assumptions
Sources reviewed
Draft for professional review - not a professional determination.
```

ID prefixes: `W-1` what worked, `N-1` what did not work, `RC-1` root cause,
`R-1` recommendation.

## Owner perspective prompts

When the firm profile perspective is owner, also look for evidence on:

- Quality and completeness of the owner's requirement documents named in the
  profile, and when they were frozen.
- Contractor and designer selection, scope split and contract strategy.
- Design review effectiveness at each approval gate the profile lists.
- Change governance: approval thresholds, cycle times, causes of change.
- Quality, commissioning and qualification interfaces, and turnover package
  completeness and timing.
- Readiness for operation: training, spare parts, maintenance setup and
  handover to operations.
