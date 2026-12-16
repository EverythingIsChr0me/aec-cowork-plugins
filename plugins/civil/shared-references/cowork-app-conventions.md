# Cowork app conventions (apply when a Civil Engineering for Cowork skill builds an app)

Several skills in this toolkit build a small interactive app (dashboard,
viewer, planner, reviewer) instead of, or as well as, a written answer. Build
it the same way every time so users recognize it and IT can trust it.

## Form

- One **self-contained HTML file**: HTML, CSS and JavaScript inline, data
  embedded as a JSON block (`<script type="application/json" id="data">`).
  It must open by double-click from OneDrive or a local folder, offline.
- **No external network calls** from the app: no CDNs, fonts, analytics, map
  tiles or APIs. Use the browser's built-in canvas, SVG and WebGL. If a
  feature truly needs a library, say so and ask before adding it.
- **No secrets, tokens or personal data** beyond what the user supplied for
  the task. Never embed mail bodies; summarize and link instead.
- File name follows the firm profile's `numbering.file_name` pattern, with
  `.html`. Save it where the user asks; default to the user's OneDrive.

## Layout and style

- Header: app name, project or scope, data "as of" timestamp, profile name.
- Neutral, professional styling: light background, dark text, one accent
  color, system font stack, readable at 100% zoom on a laptop. No gradients,
  no emoji, no decorative imagery.
- Every table sortable and filterable; every list has a count.
- Print stylesheet so **Print / Save as PDF** gives a clean report.
- Keyboard accessible: focus styles, labels on inputs, sufficient contrast.

## Data and evidence

- Every record that came from Microsoft 365 or a supplied file carries its
  **source** (document name plus page or sheet, or a link to the message,
  meeting or file). Show it on hover or in a "Source" column.
- Store user edits (status changes, corrections, notes) in `localStorage`
  keyed by the file name, and provide **Export JSON / CSV** and **Import**
  buttons so work is not lost when the file is regenerated.
- Never silently drop records. If something could not be parsed, list it in
  a visible "Could not read" panel.

## Refresh and scheduling

- If the user wants the app refreshed on a schedule (for example, every
  morning), offer to set up a recurring Cowork task that regenerates the file
  from the same sources and preserves exported user state. If scheduling is
  not available in the current surface, give the user the exact prompt to
  rerun.
- Each regeneration overwrites the same file name and bumps the "as of"
  timestamp; keep the previous version only if the user asks.

## Footer

Every app shows the guardrail footer from `professional-guardrails.md`
(`Draft for professional review - not a professional determination.`) or
the skill's own stronger disclaimer (for example, screening aid).

## Before you hand it over

1. Re-read the app's data block against the sources: counts match, no
   invented values, every number traceable.
2. Confirm the app opens without errors and without network access.
3. Tell the user in three lines or fewer what it does, where it is saved,
   and what they must check.
