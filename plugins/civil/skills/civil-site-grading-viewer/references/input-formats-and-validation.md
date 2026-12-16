# Input formats and validation (civil-site-grading-viewer)

Use this file to parse survey point data and run QA before any surface is
built. The goal is a point set the engineer trusts, with every excluded or
unreadable row accounted for.

## Supported formats

Accept only the formats in the firm profile's `site_grading.input_formats`.
If the user supplies something else (for example, a PDF of a point table),
say so and ask for an export in a supported format.

### CSV point file (PNEZD or PENZD)

- Columns: Point number, Northing, Easting, Elevation (Z), Description.
  PENZD swaps Easting and Northing. Delimiters may be comma, tab, space or
  semicolon; detect from the first ten data rows.
- A header row is optional. Treat the first row as a header if any of
  columns 2 to 4 is non-numeric.
- Order detection: if the user does not say which order, compare the
  column ranges. In most US state plane systems Northing and Easting values
  differ in magnitude; if one column is consistently larger, report which
  order you inferred and ask the user to confirm. Never silently swap.
- Descriptions may contain commas inside quotes. Keep the raw description;
  derive a code from the first token (for example, `EP`, `TC`, `FL`, `FS`,
  `GB`, `TOPO`).

### LandXML

- Read `CgPoints/CgPoint` (name, code, "N E Z" text) and `Surfaces/Surface`.
- For a surface, read `Definition/Pnts/P` (id plus "N E Z") and
  `Definition/Faces/F` (three point ids). If faces are supplied, offer to
  use the supplied triangulation instead of rebuilding it, and say which
  you used.
- Read `Breaklines` when present and pass them to the TIN as constraints.
- Units: read `Units/Imperial` or `Units/Metric` and the linear and
  elevation unit attributes. Read `CoordinateSystem` attributes if present
  and note them as stated; do not reproject.
- Multiple surfaces in one file: list them by name and ask which is
  existing and which is proposed.

### DXF

- Use `POINT` entities with a non-zero Z, `INSERT` blocks whose insertion
  point has Z (common for survey point blocks; read attribute values for
  point number and description), and `LWPOLYLINE` with elevation or
  `POLYLINE` / 3D polyline vertices.
- Treat 3D polylines as breaklines; densify their vertices into the point
  set only if the user asks.
- Record the layer name for each entity; layers often separate existing,
  proposed and annotation. Ask before mixing layers into one surface.
- Ignore text, dimensions and 2D entities with Z = 0, but count them in the
  parse log so nothing is silently dropped.

### Excel point table

- Find the header row (first row with at least three of: point, north,
  east, elev, z, desc). Read each worksheet separately and report which
  sheet was used.
- Strip thousands separators and unit suffixes (for example, "ft").
  Cells with formulas: use the calculated value.

## Units and datum

- Horizontal: record the coordinate system and units as stated (state plane
  zone, local assumed system, or "not stated"). Do not reproject.
- Vertical: follow `site_grading.vertical_datum_note`. Record datum (for
  example, NAVD88) and units. If not stated, ask; if the user proceeds,
  label elevations "datum not stated".
- Feet vs meters hint: if all elevations are under 100 and relief is under
  about 3, or the file says metric, ask before assuming. US survey feet vs
  international feet differences are below viewer precision; note the
  stated unit only.

## QA checks

Run every check, report each one in the Input QA table even when the
result is zero, and never delete a point without listing it.

| Check | Rule | Default action |
| --- | --- | --- |
| Point count | Parsed rows per file and in total | Report |
| Could not read | Rows with missing or non-numeric N, E or Z | List with file and line; exclude |
| Exact duplicate | Same N, E and Z (to 0.01 ft) | Keep first; exclude the rest; list |
| Near duplicate, same Z | Within 0.1 ft horizontally, Z within 0.05 ft | Flag; keep both |
| Coincident, different Z | Within 0.1 ft horizontally, Z differs by more than 0.05 ft | Flag as possible vertical face (curb, wall) or bust; ask; keep both only if a breakline separates them, otherwise keep the one the user picks |
| Null or zero Z | Z blank, 0 or a sentinel such as -999 | Exclude; list |
| Elevation outlier | Robust z-score of Z against its 12 nearest neighbors, using median and MAD, above 3.5 | Flag; keep; highlight in app |
| Impossible jump | Slope to every neighbor above 100% (1:1) where no breakline is present | Flag as likely bust; keep; highlight |
| Extents sanity | Bounding box over 2 miles on a side, or isolated point more than 10 x median spacing from the rest | Flag; ask |
| Swapped columns | Order inferred differs from the stated order | Ask; do not swap silently |
| Mixed layers or codes | DXF layers or description codes suggesting existing and proposed mixed | Ask before building one surface |

Tolerances above are defaults; show them in the QA table so the user can
change them.

## Parse log

Keep a parse log with: file name, format detected, rows or entities read,
rows parsed, rows could not read, points used, points excluded (by reason).
The counts must reconcile: parsed = used + excluded, and read = parsed +
could not read. Show the log in the app's Input QA panel and in the written
summary.

## What to ask, and when

Ask once, in a single message, after parsing and before building the
surface, only for items that are missing or ambiguous: column order,
coordinate system, vertical datum, existing vs proposed, layers to use,
accessible routes and area types. If the user says to proceed, record every
unanswered item under *Open questions / assumptions* with who should answer
it (usually the surveyor of record or the engineer of record).
