# Surface and flow methods (civil-site-grading-viewer)

This file defines how every number in the viewer is computed, what it
means and where it stops being reliable. Quote the method next to each
number in the outputs.

## TIN surface

- Build a Delaunay triangulation of the used points in plan (N, E). Honor
  breaklines as constrained edges when supplied; say "constrained Delaunay"
  if any breaklines were used.
- Trim exterior triangles whose longest edge exceeds the maximum edge length
  (default 3 x the median edge length). Report the value used and the count
  trimmed. Trimming prevents long slivers across voids from inventing
  surface where there is no data.
- The surface is only as good as the point density. Areas with sparse points
  (triangle area above 4 x median) are shaded as "low density" in the app.

## Slope of a triangle

For a triangle with vertices (x1, y1, z1), (x2, y2, z2), (x3, y3, z3),
where x is Easting and y is Northing, compute the plane z = a x + b y + c
through the three points. Then:

- Slope (percent) = 100 x sqrt(a^2 + b^2).
- Downhill direction (aspect) = direction of the vector (-a, -b) in plan,
  reported as an azimuth from north.
- Ratio form for steep slopes: H:V = 1 / sqrt(a^2 + b^2) (for example, 33%
  is about 3:1).

## Surface metrics

| Metric | Definition | Limits |
| --- | --- | --- |
| Extents | Min and max N and E of used points; plan area of the trimmed TIN in sf and acres (43,560 sf per acre) | Area excludes trimmed voids |
| Min / max elevation | Lowest and highest used point, with point IDs | Only as good as the outlier review |
| Total fall | Max elevation minus min elevation | Relief, not a flow path drop |
| Overall grade | Total fall divided by plan distance between the high and low points, in percent | A single straight-line number; ignores the path water takes |
| Average slope (area-weighted) | Sum of (triangle slope x triangle plan area) / total plan area | The better "typical slope" number; sensitive to busts |
| Slope distribution | Plan area by slope bin | Bins in SKILL.md outputs |
| Steepest areas | Top ten triangles or clusters of adjacent triangles by slope, with centroid N, E | Check against outliers before reporting |
| Flat areas | Connected triangles with slope below the paved-area minimum in `site_grading.check_thresholds` | Whole-site screen unless the user gave area types |

## Accessible route checks

Apply ADA thresholds from `site_grading.check_thresholds` only along routes
the user identifies.

- Sample the route every 2 ft (user adjustable) on the TIN.
- Running slope = elevation change / horizontal distance along the route
  over each 2 ft segment, and over the full route.
- Cross slope = slope of the TIN plane perpendicular to the route at each
  sample. With the route unit vector u = (ue, un) in plan, the perpendicular
  is p = (-un, ue) and cross slope (percent) = 100 x |a pe + b pn|.
- Report max, mean and the length exceeding each threshold. A TIN built from
  survey shots at typical spacing cannot resolve a 2% cross slope reliably
  where points are far apart; set confidence Low where the route crosses
  low-density triangles.

## Flow direction and flow paths

- Each triangle drains in its downhill direction (aspect above). Draw one
  arrow per triangle at the centroid, length scaled to slope.
- Flow path: from a seed point, step in the downhill direction of the
  current triangle until it crosses an edge, then continue in the next
  triangle. When the downhill direction points into an edge shared with a
  triangle that drains back, follow the edge downhill (channel). Stop at a
  sink, a boundary or after 10,000 steps.
- Seeds: a regular grid (default every 25 ft) for the flow layer, plus any
  point the user clicks.
- Outlets: boundary edges where paths leave the surface; report location and
  the share of seeds that reach each.

## Sinks and ponding

- Local minimum: a vertex lower than all of its neighbors.
- Depression: run a priority-flood fill on the TIN vertices. For each
  depression, the spill elevation is the lowest point on its rim; ponded
  depth = spill elevation - low elevation; ponded area = plan area below the
  spill elevation inside the depression.
- Ignore depressions shallower than 0.05 ft by default (survey noise) and
  report how many were ignored.
- A sink can be real (a designed inlet location or basin), a missing inlet
  in the survey, or a bust. The output says which inlets the user should
  confirm; it never states that a site floods.

## Rainfall animation

- Particles drop at random over the surface and move along steepest descent,
  collecting in sinks and leaving at outlets. Speed is visual only.
- Caption it with `site_grading.rainfall_note`. No intensity, duration,
  runoff coefficient, time of concentration, flow rate or volume is computed
  or implied. For drainage design, the engineer uses the agency's hydrology
  method and the project drainage report.

## Cut and fill

Compute only where the existing and proposed surfaces overlap.

### Grid method (default)

- Lay a square grid over the overlap area. Default cell 5 ft; increase so the
  grid stays under about 250,000 cells, and state the size used.
- At each cell center, depth = proposed Z - existing Z. Positive is fill,
  negative is cut.
- Volume per cell = depth x cell area. Sum positive cells for fill and
  negative cells for cut. Convert cubic feet to cubic yards by dividing by
  27.
- Net = fill - cut (positive means import, negative means export, before any
  shrink or swell).

### TIN prism method (cross-check)

- Overlay both TINs, intersect into a composite TIN of the difference
  surface, and sum the prism volume of each composite triangle (plan area x
  mean of the three vertex depths), split at the zero line.
- If grid and prism results differ by more than 5% of the larger of cut or
  fill, say so and suggest a smaller grid.

### Caveats to print with every cut/fill table

- Geometric volumes between two surfaces only. No shrink, swell, compaction,
  stripping, overexcavation, pavement section, building pad section or
  utility trench spoils unless the user supplies the factors or depths.
- Accuracy depends on point density on both surfaces and on the overlap
  boundary. Not an earthwork quantity of record.

## Worked example (made-up numbers)

A 200 ft x 100 ft pad: existing grades are flat at elevation 100.00; the
proposed pad is at 101.50 over the whole area. Grid 5 ft gives 800 cells of
25 sf. Fill per cell = 1.50 x 25 = 37.5 cf. Total fill = 800 x 37.5 =
30,000 cf = 1,111 CY. Cut = 0 CY. Net = 1,111 CY fill (import), before
shrink or swell.
