# Getting started

This page takes you from "the plugins are deployed" to your first finished draft. If your admin hasn't deployed them yet, send them [Admin setup](admin-setup.md).

## What you need

- A Microsoft 365 Copilot licence with access to Cowork
- At least one of the AEC plugins deployed to you by your admin
- A file to work on, or one of the [sample files](../examples/README.md)

## 1. Switch the plugins on

Admin-deployed plugins start **switched off** for each user.

1. Go to [copilot.cloud.microsoft](https://copilot.cloud.microsoft) and select **Plugins** in the left pane.
2. On the **Cowork** tab, under **Added**, select **Manage all**.
3. Switch on the AEC plugins you want to use.

![The Added plugins list with four AEC plugins switched on](../assets/screenshots/plugins-enabled.png)

> [!WARNING]
> If you also see an older plugin called **AEC for Cowork**, leave it switched off. It contains earlier copies of the same skills and makes results less predictable. See [Limitations](limitations.md#known-issues).

## 2. Start a Cowork task

1. Select **New** in the left pane.
2. In the message box, make sure **Cowork** is selected rather than **Chat**.
3. Select **+** to attach your files. Markdown, CSV, text, Word, Excel and PDF files all work.
4. Type or paste your request and press Enter.

Cowork works through the task in steps. Most of the examples in this repository take 3 to 6 minutes.

## 3. Write a good request

The skills load automatically when your request matches what they do. You don't need to name a skill. Good requests share four things:

| Include | Example |
| --- | --- |
| Your role | *I'm the estimator on Northgate Clinic Expansion.* |
| The files and what each one is | *Attached are the Rev A and Rev B estimate, the basis of estimate and a subcontractor quote.* |
| The result you want | *Give me a cost variance brief against the budget.* |
| Anything to check | *Track allowances and exclusions.* |

Start with the [prompt library](prompts.md) and change the details to suit your project.

## 4. Check the result

Every result is a **draft for professional review**. Before you use it:

- Read the **missing or unclear** section first. The skills list what they couldn't find instead of guessing.
- Check numbers, dates and names against your source files. Each finding cites where it came from.
- Confirm any numbering the skill proposed, such as minutes references or RFI numbers.
- Open generated Word or Excel files from the **Output** list in the Workspace pane.

To see which skill Cowork used, look under **Plugins** in the Workspace pane on the right.

![A finished Cowork task with the Workspace pane showing the output file and plugin used](../assets/screenshots/meeting-minutes-result.png)

## Next steps

- Browse the guide for your plugin: [Project Delivery](plugins/project-delivery.md), [Construction Ops](plugins/construction-controls.md), [Design Production](plugins/design-production.md), [Building Systems](plugins/building-systems.md) or [Civil](plugins/civil.md).
- Try a [worked example](../examples/README.md) and compare your result with the expected findings.
