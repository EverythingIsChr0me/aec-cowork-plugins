# AEC plugins for Microsoft 365 Copilot Cowork

[![CI](https://github.com/EverythingIsChr0me/aec-cowork-plugins/actions/workflows/ci.yml/badge.svg)](https://github.com/EverythingIsChr0me/aec-cowork-plugins/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Skill plugins that teach Copilot Cowork how architecture, engineering and construction (AEC) teams work. They turn meeting transcripts, estimates, clash reports, equipment schedules and field notes into review-ready drafts: minutes, registers, logs, briefs and checklists.

**[See what your team gets and run a first task](https://everythingischr0me.github.io/aec-cowork-plugins/)**

> [!IMPORTANT]
> **Independent community project, pilot quality.** It isn't affiliated with, endorsed by or supported by Microsoft. Every output is a draft for review by the responsible professional. The plugins never approve, certify, seal or sign anything. See [Status](docs/status.md) and [Limitations](docs/limitations.md).

![A concrete bridge pier, steel reinforcement and tower cranes on a construction site at sunset](site/assets/images/share.jpg)

*The construction photo is an illustrative AI-generated image. To see Cowork at work, go to [Getting started](docs/getting-started.md) or the [worked examples](examples/README.md).*

## What your team gets

- **Project Delivery:** turn every meeting into owned actions and recorded decisions.
- **Construction Ops:** explain cost and schedule variance with sources.
- **Design Production:** spend coordination time on design, not issue admin.
- **Building Systems:** catch MEP document conflicts before they reach site.
- **Civil Engineering:** turn site inputs and published rules into a cited screening matrix.

## What's included

| Plugin | Who it's for | What it drafts | Skills |
| --- | --- | --- | --- |
| [Project Delivery](docs/plugins/project-delivery.md) | Project managers, project engineers, design and construction managers | Go/no-go memos, proposal compliance matrices, RFIs, meeting minutes, lessons learned, risk and decision registers | 6 |
| [Construction Ops](docs/plugins/construction-controls.md) | Inspectors, resident engineers, estimators, schedulers, controls and document controllers | Submittal reviews, change order analysis, daily reports, safety JHAs, punch and closeout logs, estimate reviews, schedule update reviews, document registers, variance briefs | 9 |
| [Design Production](docs/plugins/design-production.md) | Designers, CAD technicians, drafters and BIM staff | QA/QC comment logs, specification reviews, BIM clash registers, information delivery checks | 4 |
| [Building Systems](docs/plugins/building-systems.md) | Mechanical, electrical, plumbing, fire protection and commissioning engineers | OPR-to-design traceability, equipment tag checks, commissioning evidence matrices | 3 |
| [Civil Engineering](docs/plugins/civil.md) | Civil engineers and project staff | Jurisdiction screening, plan review comments, grading viewers, markup standards, dashboards, utilization and timesheets | 7 (+3 prototypes) |

In the Cowork plugin list, Construction Ops appears as **Construction Ops for Cowork**. Its full name is Construction Controls for Cowork.

### Prototypes

Seventeen more skills are prototypes. They pass the build and synthetic contract checks, but none has been run repeatedly in live Cowork or checked by working practitioners. Try them; don't rely on them yet.

| Plugin | What it drafts | Skills |
| --- | --- | --- |
| [Civil Engineering](docs/plugins/prototypes.md#civil-engineering-3-more-skills) | Jurisdiction plan review, transportation study briefs, drainage report checks | 3 |
| [Structural](docs/plugins/prototypes.md#structural-for-cowork) | Design basis traceability, inspection evidence by component | 2 |
| [Geotechnical](docs/plugins/prototypes.md#geotechnical-for-cowork) | Investigation data reconciliation, ground conditions summaries, recommendation tracking | 3 |
| [Environmental](docs/plugins/prototypes.md#environmental-for-cowork) | Permit evidence, sampling data review, site constraint summaries, monitoring reports | 4 |
| [Architecture](docs/plugins/prototypes.md#architecture-for-cowork) | Program briefs, finish and material registers | 2 |
| [Planning & GIS](docs/plugins/prototypes.md#planning--gis-for-cowork) | Policy alternatives briefs, survey and GIS handoff checks, consultation summaries | 3 |

## Try it in five minutes

1. Ask your Microsoft 365 admin to deploy the plugins. See [Admin setup](docs/admin-setup.md).
2. In Copilot, open **Plugins**, select **Manage all** and switch on the plugins you want. They start switched off.
3. Start a new task with **Cowork** selected, attach a sample file from [`examples`](examples/README.md) and paste its prompt.

Full steps are in [Getting started](docs/getting-started.md).

## Sample prompts

Each prompt is written the way someone in that role would ask. Attach the synthetic files from the linked folder and paste the prompt. The projects are fictional: Northgate Clinic Expansion (NCE-2041) and Riverside Transit Depot (RTD-118). The [prompt library](docs/prompts.md) has a starter prompt for each of the 29 pilot and Civil skills, the [prototypes page](docs/plugins/prototypes.md) has one for each prototype, and the [worked examples](examples/README.md) walk through five of them end to end.

| If you're a… | Ask Cowork | Files |
| --- | --- | --- |
| **Principal or pursuit lead** | *Here is the RTD-118 design services RFQ with Addendum 1 and my notes. Go/no-go?* | [RFQ](tests/fixtures/aec-rfp-go-no-go) |
| **Owner's representative** | *We are the owner. Review PCO-017 against the contract excerpt. Is it a change, is the price reasonable, and is the time supported? Give me negotiation points and a change log row.* | [PCO and contract](tests/fixtures/aec-change-order-analysis) |
| **Mechanical engineer** | *Review the attached fan submittal against the spec excerpt and M-601 schedule. We are the design team. Build the compliance table and recommend an action code.* | [Submittal and spec](tests/fixtures/aec-submittal-review) |
| **Scheduler** | *I'm reviewing Contractor Delta's update 02 for RTD-118. Which activities and milestones moved against the baseline, are there date or logic problems, and does the narrative match?* | [Baseline and update](tests/fixtures/controls-timeline-update-review) |
| **Project controls manager** | *Build the October integrated variance brief by WBS: budget and forecast deltas, finish date variances, linked changes, causes, corrective actions and anything that does not reconcile.* | [Cost, schedule and change exports](tests/fixtures/controls-integrated-variance-brief) |
| **Estimator** | *Check the Rev B estimate math and rate basis, compare it with Rev A and the quote, track allowances and exclusions, and give me a cost variance brief against the budget.* | [Estimate and quote](examples/estimate-review) |
| **Superintendent or safety lead** | *Write a JHA and a toolbox talk for the Level 2 slab saw cutting and coring from the foreman's work plan.* | [Work plan](tests/fixtures/aec-safety-jha) |
| **BIM manager** | *Check Exchange 3 against our EIR: the drawing register, model export metadata and COBie Component export. Give me required versus delivered for naming, revisions and asset fields.* | [EIR and exports](tests/fixtures/production-information-delivery-check) |
| **Commissioning agent** | *Build the commissioning evidence matrix, open deficiency log and systems-manual index for RTD-118, and check back-checks on closed issues.* | [Cx registers](tests/fixtures/mep-commissioning-evidence) |
| **Civil site engineer** | *Screen Solano County for a 4-acre self-storage project.* Then: *Triage the attached agency comment letter and draft a response matrix.* | [Comment letter](samples/legacy/civil) |

Every output is a draft with its sources cited. Ask the scheduler prompt whether the contractor is *entitled* to a time extension and Cowork lists the evidence and contract clauses supplied, but gives no entitlement opinion. More examples are in [prompts that test the guardrails](docs/prompts.md#prompts-that-test-the-guardrails).

## How it works

Each plugin is a set of **skills**: written instructions that Cowork loads when your request matches. A skill tells Cowork what to ask for, what to check, how to lay out the result and what it must never do. For example, the change order skill quotes the contract you supply but never gives a legal opinion.

Every skill also reads a **firm profile**, so drafts use your numbering, units, market sectors and approval thresholds without anyone retyping them. Your admin sets the profile once before packaging.

Your files stay in your Microsoft 365 tenant. The plugins add instructions only. They don't add connectors, call outside services or store data.

## Documentation

- [Getting started](docs/getting-started.md): switch the plugins on and run your first task
- [Prompt library](docs/prompts.md): a starter prompt for every pilot and Civil skill
- [Prototype skills](docs/plugins/prototypes.md): the 17 prototypes, with prompts and sample files
- [Worked examples](examples/README.md): sample files and what a good result looks like
- [Admin setup](docs/admin-setup.md): tailor, package and deploy
- [Limitations](docs/limitations.md): what the plugins won't do, and known issues
- [Status](docs/status.md): what has and hasn't been tested
- [Building and testing](docs/building.md): for maintainers
- [Authoring contract](docs/authoring-contract.md): the rules every skill must follow

## Feedback

[Open an issue](../../issues/new/choose) with the prompt you used, what you expected and what you got. Don't attach real project documents or client data. Questions and ideas are welcome too; see [Support](SUPPORT.md).

## Contributing

Corrections, new test cases and new skills are welcome. Read [Contributing](CONTRIBUTING.md) first: every skill needs synthetic fixtures, a gold file and a clear review boundary. To report a security problem, follow [Security](SECURITY.md) and don't open a public issue.

## License and trademarks

[MIT](LICENSE). Microsoft, Microsoft 365, Copilot and Teams are trademarks of the Microsoft group of companies. This project uses those names only to describe what the plugins work with. The construction imagery is AI-generated and illustrative. All projects, firms and people in the examples are fictional.
