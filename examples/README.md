# Worked examples

Each folder has synthetic input files, a prompt to paste and the findings a good result should contain. Use them to try the plugins, to demo them, or to check that a deployment works.

| Example | Plugin | What it shows | Time |
| --- | --- | --- | --- |
| [Meeting minutes](meeting-minutes/README.md) | Project Delivery | Turns a Teams transcript into formal minutes that carry open items forward | About 3 minutes |
| [Estimate review](estimate-review/README.md) | Construction Ops | Finds a math error, a dropped allowance and a quote mismatch in a two-revision estimate | About 2 minutes |
| [BIM clash triage](bim-clash-triage/README.md) | Design Production | Merges two clash exports and catches a reopened issue and a missing assignee | About 2 minutes |
| [Equipment tag check](equipment-tag-check/README.md) | Building Systems | Reconciles schedule revisions, spec and selections tag by tag | About 3 minutes |
| [Utilization planner](utilization-planner/README.md) | Civil Engineering | Projects year-end utilization from pasted timesheet data | About 3 minutes |

## How to run an example

1. Make sure the plugin is switched on. See [Getting started](../docs/getting-started.md#1-switch-the-plugins-on).
2. Download the files in the example's folder.
3. Start a new **Cowork** task, attach the files and paste the prompt.
4. Compare the result with the **What to look for** list.

Wording varies from run to run. A result is good if it reaches the same findings, cites the source for each one and lists what it couldn't confirm.

## About the sample data

Everything here is fictional: Northgate Clinic Expansion (NCE-2041), its people, firms, quotes and numbers. The files contain deliberate errors and gaps for the skills to find. More input sets, one for each skill, are in [`tests/fixtures`](../tests/fixtures).
