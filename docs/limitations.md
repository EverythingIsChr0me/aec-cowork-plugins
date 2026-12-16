# Limitations

Read this before you rely on the plugins for project work.

## What the plugins are

- **Drafting aids.** Every output is a draft for review by the responsible professional. Each one says so at the end.
- **Instructions, not software.** Each skill is a Markdown file that tells Cowork how to approach a task and what to check. The plugins add no connectors, services or data stores.
- **Only as good as the inputs.** The skills work from the files you attach and the Microsoft 365 data you can already see. When something is missing they say so rather than guess, but they can't check what they can't see.

## What they will never do

- Approve, certify, seal or stamp anything: designs, submittals, payments, safety plans, tests or models
- Give a legal opinion, or decide whether a contractor is entitled to more time or money
- Send, file or issue anything. You decide what leaves your desk.
- Size structures, systems or drainage, or select equipment
- Read other people's mail, timesheets or utilization

## Known issues

| Issue | Effect | What to do |
| --- | --- | --- |
| **Prototype skills.** The 17 [prototypes](plugins/prototypes.md) have passed only build and synthetic checks. | Their outputs haven't been reviewed by practitioners, and how reliably Cowork picks them hasn't been measured. | Use them with a small test group and synthetic or non-sensitive files. |
| **Many plugins at once.** Skill selection with all ten plugins switched on hasn't been validated. An early test scored below target. | Cowork may pick a neighbouring skill, or none. | Give each team only the plugins it needs. |
| **Older duplicate plugin (earlier deployments only).** The earlier AEC for Cowork plugin contains copies of several skills with the same names. | If both are switched on, which copy runs is unpredictable. The Workspace pane may also credit **AEC for Cowork** even when it's switched off, as in the meeting minutes screenshot. | Keep AEC for Cowork switched off or unassigned. Admins should retire it once the new plugins are rolled out. |
| **Plugins start switched off.** | Assigned plugins do nothing until each user switches them on. Cowork answers without the skill. | See [Getting started](getting-started.md#1-switch-the-plugins-on). |
| **Firm profile shows through.** | Everything in the firm profile can appear in outputs, even when it doesn't fit the project. | Keep the profile short and general. See [Tailor the plugins to your firm](admin-setup.md#tailor-the-plugins-to-your-firm). |
| **Slow to arrive.** | A new plugin took up to two hours to reach users in testing, and an update up to 35 minutes. | Plan rollouts and fixes with this delay in mind. |
| **Limited evaluation.** | The skills have been checked against synthetic examples, not measured across repeated live runs. | See [Status](status.md). |

## Data

- The plugins contain no customer data. All examples use fictional projects and people.
- Outputs are produced by Cowork under your organization's Microsoft 365 Copilot terms and data protections.
- Generated files are saved where Cowork normally saves them. Review them before sharing.
