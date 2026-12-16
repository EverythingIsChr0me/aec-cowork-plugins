# Prototype skills

> [!WARNING]
> **Prototypes.** These 17 skills pass the build checks and their synthetic test contracts. None has been run repeatedly in live Cowork or checked by working practitioners, so none is recommended for production use. Try them on the synthetic files below, and [tell us](../../README.md#feedback) what works and what doesn't.

The prototypes add five plugins (Structural, Geotechnical, Environmental, Architecture, and Planning & GIS) and three more Civil skills. Each prototype is built around one recurring, documented task. Like every skill in this repository, each one works only from the files you supply. It cites the source record behind each finding and states what the inputs don't cover.

Build them with `--scope roadmap` (prototypes only) or `--scope full` (everything). See [Building and testing](../building.md).

## Civil Engineering (3 more skills)

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Jurisdiction plan review (`civil-jurisdiction-plan-review`) | Check county or city civil sheets against the issued checklist and edition you attach. Caltrans criteria stay with `civil-caltrans-plan-review`. | *Review these county civil sheets against the attached issued checklist.* |
| Transportation study brief (`civil-transportation-study-brief`) | Brief a traffic study, keeping scenarios, count periods and reported measures separate. | *Brief this traffic study. Keep the scenarios and count periods separate.* |
| Drainage report review (`civil-drainage-report-review`) | Check that a drainage report's criteria, inputs and reported results agree, without rerunning the model. | *Check this drainage report's inputs and results against the governing criteria.* |

## Structural for Cowork

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Design basis review (`struct-design-basis-review`) | Trace the design basis, loads and seismic criteria to their code editions and the calculation index. | *Trace the design basis and seismic criteria to their source editions and the calc index.* |
| Inspection evidence (`struct-inspection-evidence`) | Compile qualified inspection observations, ratings and photos by component without assigning a condition rating. | *Compile the bridge inspection evidence by component. Don't assign a condition rating.* |

## Geotechnical for Cowork

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Investigation data review (`geo-investigation-data-review`) | Reconcile the sample register, field logs and lab results by hole and sample interval. | *Reconcile the sample register, borehole logs and lab results by hole and depth.* |
| Ground conditions summary (`geo-ground-conditions-summary`) | Summarize ground and groundwater conditions, keeping observations apart from earlier interpretations. | *Summarize ground conditions from these logs. Keep observations apart from interpretation.* |
| Recommendations tracker (`geo-recommendations-tracker`) | Track whether recommendations from an issued geotechnical report appear in the plans and construction records. | *Track which of the report's recommendations made it into the plans and the field records.* |

## Environmental for Cowork

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Permit evidence (`env-permit-evidence`) | Reconcile effective permit conditions with inspection and reporting evidence for a period. | *Match each permit condition to the inspection and reporting evidence for Q3.* |
| Sampling data review (`env-sampling-data-review`) | Reconcile the sample and custody register with lab results, keeping qualifiers and limits. | *Reconcile the sample register, chain of custody and lab results. Keep the qualifiers.* |
| Site conceptual summary (`env-site-conceptual-summary`) | Summarize groundwater and ecological constraints from existing reports, without inferring new pathways or species absence. | *Summarize the groundwater and ecology constraints from these existing reports.* |
| Monitoring and remediation report (`env-monitoring-remediation-report`) | Draft a period report from approved objectives, comparable results and progress records. | *Draft the monitoring period report from these objectives, results and progress logs.* |

## Architecture for Cowork

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Program brief (`arch-program-brief`) | Build a program brief from user interviews, room requirements and constraints, recording who set each requirement. | *Build a program brief from these interviews and the room requirements.* |
| Finish and material register (`arch-finish-material-register`) | Reconcile interior finish and FF&E tables, or a landscape planting and material schedule, against specs and product records. | *Reconcile the finish and FF&E schedule against the spec sections and product data.* |

## Planning & GIS for Cowork

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Policy alternatives brief (`planning-policy-alternatives-brief`) | Compare documented alternatives against adopted policy, keeping urban, transport and environmental evidence separate. | *Compare these alternatives against the adopted plan policies.* |
| Survey and GIS handoff (`planning-survey-gis-handoff`) | Check survey and GIS tables for provenance, coordinate system, datum, epoch, units and attribute completeness. | *Check this survey-to-GIS handoff for CRS, datum, units and missing attributes.* |
| Consultation summary (`planning-consultation-summary`) | Turn public consultation submissions into a traceable theme and response matrix that keeps dissenting views. | *Summarize these consultation responses by theme. Keep the minority views.* |

## Sample files

Each prototype has a synthetic input set at `tests/fixtures/<skill>/evidence.md`, for example [`tests/fixtures/geo-investigation-data-review`](../../tests/fixtures/geo-investigation-data-review). Attach `evidence.md` and use the prompt above. Each folder also has an `incomplete.md` file with missing and conflicting records. Use it to see how the skill flags gaps instead of guessing.

## What they won't do

- Design, size or certify anything, or assign a condition rating, a classification or a professional opinion.
- Rerun models or analyses, or create new technical recommendations.
- Infer what isn't in the supplied records, such as species absence, new contamination pathways or unrecorded approvals.
- Send, file or submit anything outside your organization.

## Held candidates

Two more candidates, `struct-interface-review` and `arch-design-review-brief`, are held out of every build. They must first show, in a comparative evaluation, that they do better than the existing skills that cover similar work. The evaluation tasks are in `tests/experiments/held-candidates.yaml`.
