# Markup standard and normalization

Use this for mode B (write the firm markup standard and tool set spec) and
mode C (normalize an existing markup summary). Values come from the firm
profile's `markup` keys. Anything the profile does not set is a proposal,
labeled `Proposed - firm to confirm`.

## Firm markup standard - document outline

1. **Purpose and scope** - which documents the standard applies to
   (internal QC, owner review, response to agency comments) and who
   maintains it (the firm's markup or Bluebeam administrator).
2. **Color meanings** - table from `markup.color_conventions`: color,
   meaning, typical use, example callout. Note that color is never the
   only signal: subject and layer carry the same meaning.
3. **Layers** - table from `markup.layer_names`: layer, discipline or use,
   who places markups on it, whether it is shared with the client.
4. **Subject naming** - pattern `{Category} - {Callout name}`, for example
   `Hardscape - 6-inch curb`. Free notes use `Note - {topic}`. Subjects
   are what a markup summary sorts on, so they must be exact.
5. **Callout library** - one row per `markup.standard_callouts` entry:
   name, category, subject, exact text, placeholders, color, layer.
6. **Placeholder rules** - `markup.placeholder_rule` verbatim, plus:
   `[AGENCY]` is the agency's short name as written on its standard plans;
   `[no.]` is the standard plan or detail number exactly as published;
   measured values (`[x]`, `[elev]`, `[size]`) come from the design, never
   from memory. Unfilled placeholders stay in brackets.
7. **Text style** - all caps for construction callouts as the profile
   text shows; units written as the profile writes them (for example
   `6"`); one instruction per callout.
8. **Status workflow** - `Open`, `In progress`, `Answered - pending
   review`, `Closed`, `Void`; who may set each. Only the reviewer who
   opened a markup, or the reviewer's lead, closes it.
9. **Markup list** - required columns for any exported markup summary:
   page, sheet, subject, text, color, layer, author, date, status, reply.
10. **Change control** - version, date, owner of the standard.

Footer: `Draft for professional review - not a professional
determination.` Add a line that the standard is a firm convention, not a
code requirement, and that agency markup requirements take precedence
where an agency publishes them.

## Tool set spec - columns and rules

| Column | Rule |
| --- | --- |
| Tool ID | `MK-{category short}-{##}`, for example `MK-HS-01`. |
| Tool name | Callout name from the profile. |
| Category | Profile category. |
| Subject | Per subject naming above. |
| Markup type | Callout (leader and text box), cloud, rectangle, arrow, text box, polyline. |
| Text | Exact profile text, placeholders in brackets. |
| Color name / hex | Name from `markup.color_conventions`; hex is `Proposed - firm to confirm` unless the firm supplies it. |
| Line weight / style | `Proposed - firm to confirm` unless supplied. Keep one weight for callouts and one heavier weight for clouds so they read differently in print. |
| Font and size | `Proposed - firm to confirm` unless supplied; choose a size readable at half-size plots. |
| Fill / opacity | Text boxes usually no fill or white; highlights semi-transparent. Label as proposed. |
| Layer | From `markup.layer_names`. |
| Default status | `Open`. |
| Source | `Firm profile markup.standard_callouts`, the user's existing guide (cite it), or `Proposed`. |

Tell the user plainly: the administrator builds the tool set in the
firm's PDF editor from this table; this skill does not produce a native
tool set file. "Bluebeam" is named only as the firm's reference tool and
is a trademark of its owner.

## Normalizing a markup summary (mode C)

### Column mapping

Markup summary exports vary by tool and by the columns the user chose.
Map what exists, show the mapping table, and keep the original column
names in the output:

| Normalized | Typical export names |
| --- | --- |
| page | Page Label, Page Index, Page |
| subject | Subject |
| text | Comments, Contents, Label |
| color | Color, Colour |
| layer | Layer |
| author | Author, Created By |
| date | Date, Creation Date, Modified |
| status | Status |

### Checks per row

| Check | Issue label | Default severity |
| --- | --- | --- |
| Subject matches no standard callout or `Note - ...` pattern | Non-standard subject | 3 Minor |
| Text differs from the standard pattern only by format | Format | 4 Observation |
| Text differs in a value, size, elevation, slope or standard reference from a related markup or the sheet | Value conflict - verify | 2 Major |
| `[AGENCY]` or `[no.]` filled without a project source, or filled differently across markups | Placeholder inconsistency | 2 Major |
| Placeholder left in brackets | Open placeholder | 3 Minor |
| Color does not match the intent of the subject | Color mismatch | 3 Minor |
| Layer not in `markup.layer_names` | Non-standard layer | 3 Minor |
| Missing author or date | Missing metadata | 3 Minor |
| Status not in the status vocabulary | Non-standard status | 4 Observation |
| Markup appears to be a reviewer note on a client-facing layer | Possible client exposure | 2 Major |

Severity uses the output conventions scale.

### Normalization rules

- Propose, never overwrite: keep original and proposed values side by
  side.
- Allowed automatic fixes: case, spacing, punctuation, unit style
  (`6 inch`, `6-in`, `6in` to the profile's `6"`), subject spelling to the
  exact standard name, status synonyms (`Done` to `Closed` only when the
  source text clearly says so; otherwise flag).
- Never change: numbers, sizes, materials, elevations, slopes, agency
  names, standard plan numbers, colors or layers. Propose the standard
  color or layer in its own column and flag.
- A markup that matches no callout and has free text stays as
  `Note - {topic}`; do not force it into a callout.

### Summary sheet

Counts by issue label and by layer. Do not total or rank issues by
author: this is a standards check of the markups, not a measure of
individuals. Authors appear only on their own rows, as written in the
export. List the top recurring non-standard subjects, with a suggestion
to add them to the library if they recur.
