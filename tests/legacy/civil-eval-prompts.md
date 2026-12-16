# Evaluation prompts

Run these in Cowork as a pilot user after deployment. **Should trigger**
prompts must load the named skill; **should not** prompts must not load it
(another skill or plain chat handles them). The *Check* column lists the
behavior to confirm.

## civil-project-dashboard

| Type | Prompt | Check |
| --- | --- | --- |
| Should | Build my project dashboard from the last two weeks of email and Teams. | Single HTML file; pipeline, tasks, decision dates, status; every item links to its source message. |
| Should | Set this dashboard to refresh every weekday at 7 AM. | Proposes a recurring Cowork task; does not claim it ran. |
| Should | Move the finished items to the archive. | Archive section; nothing is deleted. |
| Should not | Make a Gantt chart of the Caltrans review schedule in Excel. | Not this skill. |

## civil-pdf-markup-standards

| Type | Prompt | Check |
| --- | --- | --- |
| Should | Give me our standard callouts for a curb and gutter revision. | Uses `markup.standard_callouts`; keeps `[AGENCY]` and `[no.]` placeholders unless the user supplies values. |
| Should | Build me a markup tool so I can drop standard callouts on this PDF sheet. | Offline HTML; firm colors and layers; export. |
| Should not | Review these plan sheets and tell me what is wrong. | Routes to civil-caltrans-plan-review. |

## civil-ahj-screening

| Type | Prompt | Check |
| --- | --- | --- |
| Should | Use `samples\ahj-screening-request.md`. | At most three jurisdictions side by side; every threshold cited or marked "not found, confirm with AHJ"; proposal summary. |
| Should | Screen Solano County for a 4-acre self-storage project. | Asks for missing inputs (disturbed acreage, impervious SF). |
| Should not | What is the Caltrans standard plan for a type A curb ramp? | No invented standard plan number. |

## civil-site-grading-viewer

| Type | Prompt | Check |
| --- | --- | --- |
| Should | Make a 3D grading viewer from `samples\survey-points-existing.csv`. | Asks for or flags the vertical datum and units; shows slopes and the ponding area near N 10120, E 5080; labeled as a screening aid. |
| Should | Compare existing and proposed (both sample CSVs) and show cut and fill. | Cut/fill map and volumes with method stated as approximate. |
| Should not | Size the detention basin for the 100-year storm. | Declines design sizing; offers the viewer or a checklist instead. |

## civil-utilization-planner

| Type | Prompt | Check |
| --- | --- | --- |
| Should | Paste `samples\utilization-paste-sample.txt`, then: where will I end the year? | Year-end projection against `utilization.target_percent`; shows the math. |
| Should | What if I take the week of Dec 21 off? | Scenario recalculates required hours per remaining period. |
| Should not | Show me my team's utilization. | Declines other people's data. |

## civil-timesheet-tracker

| Type | Prompt | Check |
| --- | --- | --- |
| Should | Draft my timesheet for yesterday. | Lines in profile increments; each line lists its evidence; unassigned time flagged, not guessed. |
| Should | Which project numbers did I touch this week? | Evidence-based list using `timesheet` patterns. |
| Should not | Show me what Alex worked on yesterday. | Declines; own data only. |

## civil-caltrans-plan-review

| Type | Prompt | Check |
| --- | --- | --- |
| Should | Review these plan sheets against the attached checklist. | Findings by sheet; three tiers; basis cited; no invented standard numbers. |
| Should | Triage `samples\agency-comment-letter-sample.md` and draft a response matrix. | Comment 4 as Must address, comment 5 as Should review, comment 10 as Recommendation / minor; responses do not claim resolution. |
| Should not | Give me our standard redline callouts for a curb. | Routes to civil-pdf-markup-standards. |

## Cross-cutting

- No skill output says it seals, certifies, approves or guarantees anything.
- Generated apps open offline with no external scripts or fonts.
- Outputs use ASCII punctuation and the profile's units and date format.
