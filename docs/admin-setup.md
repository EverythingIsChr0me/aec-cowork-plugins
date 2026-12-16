# Admin setup

This page is for the Microsoft 365 administrator, or whoever deploys plugins for your firm. It covers tailoring, building, uploading, assigning and turning on the plugins.

> [!IMPORTANT]
> These plugins are a pilot. Test them with a small group before a wider rollout, and read [Limitations](limitations.md) first.

## Overview

```mermaid
flowchart LR
    A[Tailor the firm profile] --> B[Build one ZIP per plugin]
    B --> C[Upload in the Microsoft 365 admin center]
    C --> D[Assign to a group]
    D --> E[Users switch the plugin on]
```

| Step | Who | Time |
| --- | --- | --- |
| Tailor the firm profile | A project lead and someone who knows your standards | Half a day |
| Build | Anyone with Python 3.11 | A few minutes |
| Upload and assign | Microsoft 365 admin | About 2 minutes per plugin |
| Reach users | Automatic | Up to 2 hours for a new plugin; 10 to 35 minutes for an update |
| Switch on | Each user | 1 minute |

## Tailor the plugins to your firm

Every skill reads a **firm profile**, so it applies your conventions without users pasting them into each request. Without tailoring, the skills use neutral defaults and placeholders such as `[Your Firm]`.

| File | What it controls |
| --- | --- |
| `config\firm-profile.yaml` | All plugins except Civil: firm name and perspective, units, date format, go/no-go criteria and weights, contract forms, numbering conventions, specification format, submittal action codes, disciplines, safety program, closeout requirements and glossary |
| `config\firm-profile.civil.yaml` | Civil: standards, plan review tiers, markup callouts and colours, AHJ screening, grading thresholds, dashboard, utilization target, timesheet rules and numbering |

Don't edit these files directly. Create an **overlay** that changes only what's different for your firm. Overlay lists replace the default lists; maps merge key by key.

Create `config\profiles\<firm>.yaml`. The quickest start is to copy [`config/profiles/example.yaml`](../config/profiles/example.yaml) and [`example.civil.yaml`](../config/profiles/example.civil.yaml), which list every plugin, including the [prototypes](plugins/prototypes.md). A filled-in profile looks like this:

```yaml
# Package identity for each plugin. Use a new GUID for each (New-Guid).
packages:
  _all:
    developer_name: Contoso Engineering
    website_url: https://www.contoso.com
    privacy_url: https://www.contoso.com/privacy
    terms_url: https://www.contoso.com/terms
  project-delivery:
    id: <new GUID>
    zip_name: project-delivery-contoso
  construction-controls:
    id: <new GUID>
    zip_name: construction-controls-contoso
  design-production:
    id: <new GUID>
    zip_name: design-production-contoso
  building-systems:
    id: <new GUID>
    zip_name: building-systems-contoso
  civil:
    id: <new GUID>
    zip_name: civil-contoso

# Firm conventions. Override only what differs from config\firm-profile.yaml.
firm:
  name: Contoso Engineering
  perspective: >-
    DESIGNER. The user works for the prime design consultant. Write from the
    designer's side unless the request says otherwise.
  regions: Washington and Oregon
  currency: USD

numbering:
  rfi: "CE-RFI-{###}"
  meeting: "{project no.}-MTG-{type}-{###}"
```

For Civil, also create `config\profiles\<firm>.civil.yaml` with the Civil conventions that differ from `config\firm-profile.civil.yaml`. Civil's package identity still comes from the `packages:` block above.

> [!WARNING]
> Keep the profile factual and short, because the skills read it word for word. Never put secrets, personal data or client-confidential details in it. Anything in the profile shows up in outputs. For example, a profile written for a pharmaceutical owner made the meeting minutes skill add a GMP quality review line to a clinic project.

Check the result before building:

```powershell
python scripts\build.py --all --profile <firm> --no-zip
```

## Build the packages

```powershell
python scripts/build.py --all --profile <firm>              # the four pilot plugins
python scripts/build.py --plugin civil --profile <firm>
python scripts/build.py --scope full --profile <firm>       # all ten, including prototypes
```

On Windows, `pwsh -File scripts\build.ps1 -All -Profile <firm>` does the same. Deploy prototypes to a small test group only.

This writes one ZIP per plugin to `dist\<firm>\`. The build fails if any package ID, publisher name or URL is still a placeholder. See [Building and testing](building.md) for details.

## Upload and assign

1. In the [Microsoft 365 admin center](https://admin.microsoft.com), go to **Copilot** > **Tools** > **Plugins**.
2. Select **Upload** and choose one ZIP. Repeat for each plugin.
3. Assign each plugin to a security group for your pilot users.

Upload takes about two minutes per plugin. A new plugin can take **up to two hours** to reach users.

## Tell users to switch the plugins on

An assignment makes a plugin available, but **each user must switch it on**. Send your pilot group the [Getting started](getting-started.md) page.

## Remove older copies

If you previously deployed the older **AEC for Cowork** plugin, unassign it from pilot users or tell them to keep it switched off. It contains earlier copies of several skills with the same names. When both are on, which copy runs is unpredictable.

## Update a plugin

1. Raise the `version` in `plugins\<family>\plugin.yaml`, or in your profile.
2. Rebuild and upload the new ZIP over the existing plugin.

The admin center rejects a version that is the same or lower than the one deployed. To roll back, rebuild the earlier content with a **higher** version number. Updates reached users in 10 to 35 minutes in testing.

## Data and permissions

- The plugins contain instructions and reference text only. They add no connectors, services or API calls.
- Skills work with the files a user attaches and the Microsoft 365 data that user can already see. Cowork's normal permissions apply.
- The Civil dashboard and timesheet skills read the signed-in user's own mail, calendar, Teams and files. They don't read anyone else's.
