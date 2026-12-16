---
name: civil-site-grading-viewer
description: Builds an interactive 3D site grading and drainage viewer from survey point data (CSV PNEZD or PENZD, LandXML, DXF 3D points or polylines, Excel). Validates the points, builds a TIN surface, and reports extents, elevation range, total fall, average slope, slope distribution, steep and flat areas, and firm threshold checks. Shows steepest-descent flow arrows, flow paths, ponding sinks, an illustrative rainfall animation, contours and a profile tool and, when existing and proposed surfaces are supplied, a cut/fill depth map with volumes. Use for "build a 3D grading viewer from this survey", "show me where water ponds on this site", "what is the total fall and average slope", "check this pad for flat spots", "cut and fill between existing and proposed", "visualize this LandXML surface". Do NOT use for reviewing plan sheets - use civil-caltrans-plan-review; for marking up a grading PDF - use civil-pdf-markup-standards; for grading permit or ordinance screening - use civil-ahj-screening.
license: MIT
metadata:
  version: "1.0.0"
  author: Civil Engineering for Cowork
  category: civil-engineering
---

# 3D site grading and drainage viewer

## Purpose

Turn a survey point file into a surface the engineer can orbit, measure and
question in minutes: where the site falls, how steep it is, where water
goes and where it sits, and - when a proposed surface is supplied - how much
earth moves. The viewer is a visualization and screening aid for design
conversations and QC. It is not a grading design, not a hydrologic or
hydraulic calculation and not an earthwork quantity of record.

## Before you start

1. Read `references/firm-profile.md` (perspective, `units`,
   `site_grading.input_formats`, `site_grading.vertical_datum_note`,
   `site_grading.check_thresholds`, `site_grading.rainfall_note`),
   `references/professional-guardrails.md`,
   `references/output-conventions.md` and
   `references/cowork-app-conventions.md`.
2. Read `references/input-formats-and-validation.md` (parsing and QA rules)
   and `references/surface-and-flow-methods.md` (TIN, slope, flow, sinks,
   cut/fill and the limits of each number).
3. Confirm, in one short message and only for what is missing:
   - **Horizontal coordinate system and units** (for example, a state plane
     zone in US survey feet, or a local assumed system). Record it as stated.
   - **Vertical datum and units**, per `site_grading.vertical_datum_note`.
     If the user wants to proceed without it, label every elevation
     "datum not stated" and list it under *Open questions / assumptions*.
   - **Which file is existing and which is proposed**, if two are supplied.
   - **Accessible routes** - a polyline, polygon, point code or written
     description. ADA thresholds apply only to areas the user identifies.
   - **Area types** (paved, landscape, building pad) if they want the
     minimum slope checks applied by area; otherwise flat areas are flagged
     against the paved minimum and labeled as a whole-site screen.
   - **Contour interval**. Propose one from the relief (for example, 1 ft,
     or 0.5 ft when total relief is under about 10 ft) and confirm.
4. Perspective: the firm profile default is the consultant designing or
   checking the grading. If the perspective is OWNER, frame findings as
   questions for the consultant of record, not as redesign instructions.

## Steps

1. **Parse** every supplied file per
   `references/input-formats-and-validation.md`. Record point count per
   file, point codes or descriptions, and any breaklines (DXF polylines,
   LandXML breaklines). Rows that cannot be parsed go to *Could not read*
   with file name and line number - never drop them silently.
2. **Validate** before building anything: exact and near duplicates,
   elevation outliers (robust z-score against neighbors), impossible jumps
   between neighbors, null or zero elevations, swapped N/E columns (PNEZD
   vs PENZD), feet vs meters hints and extents sanity. Flag, do not
   delete. Exclude by default only exact duplicates and null elevations,
   list every exclusion, and let the user re-include points in the app.
3. **Build the surface** as a Delaunay TIN, honoring breaklines when
   supplied. Trim long exterior triangles with a maximum edge length
   (default 3 x median edge length, user adjustable) and report how many
   triangles were trimmed.
4. **Compute surface metrics** per `references/surface-and-flow-methods.md`:
   extents (N and E range, area in square feet and acres), minimum and
   maximum elevation with point IDs, total fall, average slope (state
   whether it is the area-weighted mean of triangle slopes or the
   high-to-low overall grade; report both, named), slope distribution by
   bin, the ten steepest areas and all flat areas below the paved-area
   minimum slope in `site_grading.check_thresholds`.
5. **Run threshold checks.** One row per entry in
   `site_grading.check_thresholds`, with its value and its source column
   copied exactly as given. Evaluate ADA rows only inside user-identified
   accessible routes (running slope along the route, cross slope across
   it); otherwise write "Not evaluated - no accessible route identified".
   Word results as "appears consistent with" or "may not meet", never
   "complies". Note that TIN slopes depend on point density and are not
   field measurements.
6. **Trace flow.** Steepest-descent direction per triangle, flow paths
   traced downhill from seed points, sinks (local minima and closed
   depressions) with spill elevation, approximate ponded depth and area,
   and outlets where flow leaves the surface boundary.
7. **Compute cut/fill** only when both an existing and a proposed surface
   are supplied. Default to the grid method; state the grid size (default
   5 ft, or larger if the site would exceed about 250,000 cells) and offer
   the TIN prism method as a cross-check. Report cut, fill and net in cubic
   yards over the overlap area only. Apply no shrink or swell unless the
   user supplies factors, and say so.
8. **Aerial imagery** only if the user supplies a georeferenced image
   (world file or known corner coordinates in the same coordinate system).
   Never fetch map tiles or imagery services.
9. **Build the viewer app** (below), then the written summary and exports.
10. **Check and hand over** per the quality bar.

## Outputs

Produce, following `references/output-conventions.md`:

1. **Summary** - files and point counts, coordinate system and datum as
   stated, total fall, average slope, number of ponding sinks, headline
   threshold results and cut/fill net if computed.
2. **Input QA table** - columns: ID, check, result, count, affected point
   IDs, action taken, source (file and line).
3. **Surface summary** - columns: ID, metric, value, units, method / basis,
   source.
4. **Slope distribution** - columns: bin (0-0.5%, 0.5-1%, 1-2%, 2-5%,
   5-10%, 10-25%, 25-33%, 33-50%, over 50%), area (sf), percent of area.
5. **Threshold checks** - columns: ID, check, threshold value, threshold
   source (verbatim from the profile), area evaluated, result, location
   (N, E or route segment), confidence.
6. **Flow and ponding** - columns: ID, type (sink or outlet), N, E, low
   elevation, spill elevation, approx. ponded depth (ft), approx. area (sf),
   contributing area (sf), notes.
7. **Cut/fill** (if computed) - columns: ID, method, grid size, cut (CY),
   fill (CY), net (CY), cut area (sf), fill area (sf), max cut (ft), max
   fill (ft), shrink/swell applied.
8. *Could not read*, *Open questions / assumptions*, *Sources reviewed*,
   the `site_grading.rainfall_note` and the footer.

Files: the HTML viewer, a summary CSV (surface summary plus threshold
checks), a cut/fill CSV when computed, and an Excel workbook with one sheet
per table if the user asks for a file.

### Viewer app

Build per `references/cowork-app-conventions.md`, using WebGL with a
canvas 2D fallback and no libraries:

- Orbit, pan and zoom; reset view; north arrow; scale bar.
- Vertical exaggeration slider (1x to 10x, default 2x, value always shown).
- Color by elevation, slope (bins above) or cut/fill depth, with a legend.
- Contour overlay at the confirmed interval, index contours labeled.
- Point inspector: click shows point ID, N, E, Z, code and the slope and
  aspect of the triangle under the cursor.
- Profile tool: draw a line, see a station-elevation profile with grade
  labels per segment, both surfaces when two are loaded.
- Flow layer: arrows per triangle, flow paths, sink markers with spill
  elevation. Rainfall animation with particles that follow steepest
  descent and collect in sinks, captioned with `site_grading.rainfall_note`.
- Threshold layer: flat areas and steep areas highlighted; accessible
  routes drawn with pass/flag coloring plus a shape cue.
- Panels: Input QA, Could not read, Surface summary, Threshold checks,
  Cut/fill. Exports: summary CSV, cut/fill CSV, PNG snapshot of the view.

## Quality bar

Before answering, check:

- Point counts reconcile: parsed = used + excluded + could not read.
- Coordinate system, vertical datum and units are stated or flagged.
- Every computed number names its method and inputs (point count, surface
  method, slope formula, grid size).
- Threshold sources are copied verbatim; ADA rows only on routes the user
  identified; no "complies" wording.
- Rainfall and flow are labeled illustrative; no runoff rates, pipe sizes
  or detention volumes are claimed.
- Cut/fill states method, grid size, overlap area and "no shrink/swell
  applied" unless factors were supplied.
- The app opens offline with no network calls and shows the footer.

## Example prompts

- "Here's the topo survey as a PNEZD CSV, NAVD88 feet. Build me the 3D
  viewer and show where water ponds."
- "Load existing and proposed LandXML for the truck court and give me cut,
  fill and net in cubic yards."
- "This is the accessible route from the parking to the entry; check
  running and cross slope along it."
- "Flag every paved area flatter than our minimum on this pad."
