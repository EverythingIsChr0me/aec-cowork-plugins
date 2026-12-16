---
name: civil-pdf-markup-standards
description: Applies the firm's standard PDF markup practice to civil plan sets. Builds a browser-based, Bluebeam-style markup app from a PDF (page images plus the extracted text layer, pan and zoom, text search and copy, and a callout palette from the firm's standard callouts, colors and layers) that exports a markup list CSV; writes a firm markup standard and tool set spec that a Bluebeam administrator can use to build a shared tool set; and normalizes an existing markup summary export to firm standards, flagging non-standard markups. Use for "mark up this plan set", "add a 6-inch curb callout", "set up our standard redline callouts", "write our markup standard", "clean up this Bluebeam markup summary", "check these markups against our standard". Do NOT use for reviewing a plan set for completeness or agency checklist items - use civil-caltrans-plan-review; for permit or jurisdiction screening - use civil-ahj-screening; for grading surfaces from survey data - use civil-site-grading-viewer.
license: MIT
metadata:
  version: "1.0.0"
  author: Civil Engineering for Cowork
  category: civil-engineering
---

# PDF markup standards

## Purpose

Make redlines look and read the same no matter who drew them, so a
designer, a reviewer and a client can tell at a glance what a markup means
and the markup list can be tracked to closure. The skill provides a simple
markup app, a written firm standard and a normalizer for existing markup
exports. It is not affiliated with Bluebeam; "Bluebeam" and "Revu" are
trademarks of their owner and are mentioned only as a reference for common
industry practice. The skill does not review the design itself.

## Before you start

1. Read `references/firm-profile.md` (perspective, `markup.tool_reference`,
   `markup.standard_callouts`, `markup.color_conventions`,
   `markup.layer_names`, `markup.placeholder_rule`, `numbering.file_name`),
   `references/professional-guardrails.md`,
   `references/output-conventions.md` and, for mode A,
   `references/cowork-app-conventions.md`.
2. Read `references/markup-app-spec.md` (mode A) and
   `references/markup-standard-and-normalization.md` (modes B and C).
3. Identify the **mode**:
   - **A - Markup app.** The user supplies a PDF plan set and wants to mark
     it up with standard callouts. Default when a PDF is attached.
   - **B - Firm standard and tool set spec.** The user wants a written
     markup standard or a spec to build a shared tool set.
   - **C - Normalize a markup summary.** The user supplies a markup summary
     export (CSV or Excel) or a list of markups and wants them checked and
     cleaned up against the firm standard.
4. Identify the **project agency standards** for placeholders. `[AGENCY]`
   and `[no.]` are filled only from a standard plan list the user supplies
   or that the project documents state (for example, a standard plan index
   on the title sheet), cited per row. Otherwise the brackets stay, as
   `markup.placeholder_rule` requires. Never fill a standard plan number
   from memory.
5. Note the **perspective**. Consultant (default): markups are internal QC
   or responses to agency comments. OWNER (for example the Caldova
   profile): markups are owner review comments to the consultant of
   record; use the Review layers and route through the project's document
   control.

## Steps - mode A, markup app

1. **Prepare the pages.** Render each PDF page to an image at a resolution
   that keeps text legible when zoomed (about 150 dpi for full-size
   sheets; lower for very large sets) and record each page's size in PDF
   points. Extract the text layer with word positions; OCR scanned pages
   and say which pages were OCR'd. List unreadable pages in *Could not
   read*.
2. **Index the sheets.** Read the sheet number and title from each title
   block so the app can navigate by sheet number, not only page index.
3. **Load the standard.** Build the callout palette from
   `markup.standard_callouts` grouped by category, the color choices from
   `markup.color_conventions` and the layers from `markup.layer_names`.
   Fill placeholders only per step 4 of *Before you start*.
4. **Build the app** per `references/markup-app-spec.md`: page images with
   an SVG markup overlay, pan and zoom, text search with highlighted hits,
   text selection and copy, the callout palette, cloud, rectangle, arrow
   and text tools, a markup list panel, and Export / Import.
5. **Be clear about write-back.** The app stores markups in its own
   overlay and exports a markup list CSV and JSON. It does not write
   annotations into the original PDF. If the current surface can write PDF
   annotations, offer that as a separate step; otherwise say so and offer
   Print / Save as PDF of the marked-up pages (images with markups) for
   transmittal.
6. If the user gives markup instructions in chat ("6-inch curb along the
   east edge of C-3"), place them using the text layer to locate the
   referenced label, mark each as `Placed by Cowork - confirm location`,
   and list them in chat.

## Steps - mode B, firm standard and tool set spec

1. Start from the profile's `markup` keys and any existing firm markup
   guide the user supplies; where they differ, show both and ask.
2. Write the standard with the outline in
   `references/markup-standard-and-normalization.md`: purpose, color
   meanings, layers, subject naming, the callout library with exact text,
   placeholder rules, status workflow and markup list columns.
3. Produce the **tool set spec** table, one row per tool, for the firm's
   Bluebeam administrator to build the tool set by hand. Do not generate
   or claim to generate a native tool set file. Values the profile does
   not set (line weights, fonts, hex colors) are labeled `Proposed - firm
   to confirm`.

## Steps - mode C, normalize a markup summary

1. Map the export's columns to the normalized columns (page, subject,
   text, color, layer, author, date, status) and show the mapping. If a
   needed column is missing, say so and continue with what is there.
2. Check every row against the standard with the rules in
   `references/markup-standard-and-normalization.md`: subject matches a
   standard callout, color matches the intent, layer is in
   `markup.layer_names`, text follows the standard pattern, placeholders
   are filled consistently, author and date present.
3. Propose normalized values. Formatting only (case, spacing, unit style,
   subject spelling); never change a value, size, elevation, slope or
   standard plan reference. Anything that needs judgment is flagged, not
   fixed.

## Outputs

Produce, following `references/output-conventions.md`:

- **Mode A**: the markup app (HTML, named per `numbering.file_name` with
  artifact `Markup`); chat summary of pages, sheets, OCR'd pages and
  palette loaded; markup list CSV with at least `page`, `x`, `y`,
  `callout`, `text`, `color`, `layer`, `author`, `date` (full column list in
  the app spec).
- **Mode B**: Word document *Firm PDF markup standard* and an Excel
  *Tool set spec* sheet with columns: Tool ID, Tool name, Category,
  Subject, Markup type, Text, Color name, Color hex, Line weight, Line
  style, Font and size, Fill / opacity, Layer, Default status, Source.
- **Mode C**: Excel workbook with *Normalized markups* (ID, page, sheet,
  original subject, standard callout, original text, proposed text,
  original color, standard color, original layer, standard layer, issue,
  severity, source row) and *Summary* (counts by issue type and layer;
  no per-author totals or rankings).
- All modes: *Could not read*, *Open questions / assumptions*, *Sources
  reviewed*, footer.

## Quality bar

Before answering, check:

- No standard plan number, agency name or detail number filled in without
  a cited project source; unfilled placeholders are visible.
- Every color, layer and callout used exists in the firm profile, or is
  flagged as non-standard.
- Markup coordinates are in PDF points with the page size recorded, so
  they can be traced back to the sheet.
- The output says plainly that markups are not written into the PDF
  unless the surface did so, and makes no claim of a native tool set
  file.
- Mode C changed formatting only; every value change is a flag, not an
  edit.

## Example prompts

- "Turn this 24-sheet grading and paving set into a markup app with our
  standard callouts on the Review-Civil layer."
- "Add a 6-inch curb and gutter callout at the north drive on C-4 using
  the city's standard plans list I attached."
- "Write our firm markup standard and a tool set spec our Bluebeam admin
  can build from."
- "Here is the markup summary from last week's QC; normalize it to our
  standard and flag anything off-standard."
