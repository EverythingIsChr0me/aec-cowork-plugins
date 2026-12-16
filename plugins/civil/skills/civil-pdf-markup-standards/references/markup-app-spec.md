# Markup app spec

How to build the mode A markup app as one self-contained HTML file per
`references/cowork-app-conventions.md`. No PDF library is loaded; Cowork
does the PDF work before the app is written, and the app works only with
what is embedded.

## What Cowork prepares before writing the app

| Item | How | Stored in the data block as |
| --- | --- | --- |
| Page images | Render each page to PNG or JPEG, about 150 dpi for full-size sheets. For large sets, lower the resolution or split the set into one app per discipline and say so. | `pages[i].image` (base64) |
| Page size | Width and height in PDF points (1/72 inch). | `pages[i].w_pt`, `pages[i].h_pt` |
| Text layer | Words with bounding boxes in PDF points, origin at the top-left of the page. OCR scanned pages. | `pages[i].words[]` as `[text, x, y, w, h]` |
| Sheet index | Sheet number and title read from each title block. | `pages[i].sheet`, `pages[i].title` |
| OCR flag | Pages whose text came from OCR. | `pages[i].ocr` |
| Standard | Callouts, colors and layers from the firm profile `markup` keys, with placeholders filled only from cited project standards. | `standard` |

If the embedded file would be very large (more than about 40 MB), stop
and offer to split the set before building.

## Layout

- **Header**: app name `Markup`, project, file name of the source PDF,
  page count, as-of time, profile name, author name.
- **Left panel**: sheet list (sheet number, title, page index, markup
  count, OCR badge) with a filter box.
- **Center**: the page view. The page image sits under an SVG overlay
  whose viewBox equals the page size in PDF points, so markup coordinates
  are page coordinates at any zoom.
- **Right panel**: tabs for *Palette*, *Search* and *Markups*.

## Navigation

- Pan by drag or arrow keys; zoom by wheel, `+` and `-`, with buttons for
  Fit page, Fit width and 100%.
- Go to sheet by typing a sheet number. Previous / next page buttons.

## Text extraction and search

- Search box finds words or phrases across all pages using the embedded
  text layer; results list page, sheet and the matching line; clicking a
  result zooms to the hit and highlights its boxes.
- Select text mode: drag a box to select words inside it; Copy puts the
  words in reading order on the clipboard.
- OCR'd pages show a note that search and copy may be incomplete.

## Markup tools

| Tool | Behavior |
| --- | --- |
| Standard callout | Pick from the palette, click the target point, then click the text location; draws a leader and a text box with the standard text. |
| Cloud | Drag a revision cloud around an area. |
| Rectangle | Drag a box. |
| Arrow | Click start and end. |
| Text | Free note; flagged `Non-standard` in the markup list. |

Every markup takes the color and layer chosen in the palette. Defaults:
color by callout intent from `markup.color_conventions` (for example, a
new curb to construct is an add; a removal note is a delete or revise),
and the first layer in `markup.layer_names` unless the user picks
another. The user can change color, layer and text on any markup.

Placeholders such as `[AGENCY]`, `[no.]`, `[x]`, `[elev]`, `[size]`,
`[type]` and `[material]` stay in brackets until the user types a value.
`[AGENCY]` and `[no.]` arrive pre-filled only if the project standards
list supplied them. The markup list shows an `Open placeholders` column
and a filter for it. While a markup is being placed, the user may click
a word in the text layer to copy its value into a placeholder; mark that
markup `Value from sheet text - confirm`.

## Markup list and status

The *Markups* tab lists every markup with sort and filter by page,
callout, color, layer, author and status. Status vocabulary from the
output conventions: `Open`, `In progress`, `Answered - pending review`,
`Closed`, `Void`. New markups start `Open`. Clicking a row zooms to it.

## Export and import

Markup list CSV columns, in this order:

`id, page, sheet, x, y, x2, y2, callout, text, color, layer, author,
date, status, open_placeholders, note, page_w_pt, page_h_pt`

- `x, y` are the anchor point (leader tip or the top-left of a shape) in
  PDF points from the top-left of the page; `x2, y2` are the text box or
  opposite corner. Bottom-left PDF coordinates are `y_pdf = page_h_pt - y`.
- `author` is the name the user enters at first launch; never another
  person's name. `date` uses the profile's `date_format`.
- Export JSON writes the same records plus the geometry of clouds and
  arrows. Import JSON or CSV restores markups and reports matched, new
  and rejected rows.
- Store working state in `localStorage` keyed by the app file name.

## Write-back and transmittal

The app does not modify the source PDF. Tell the user this in the app
header help text and in the chat hand-over. Options for transmittal:

1. Print / Save as PDF from the app: one page per sheet with markups
   drawn over the page image, plus the markup list as a table at the end.
   The result is an image-based PDF, not editable annotations.
2. Give the markup list CSV to the person who will place the markups in
   the firm's PDF editor, or to a surface that can write annotations, if
   the user has one.

## Print stylesheet

Hide panels and buttons; print each marked page at fit-to-page with its
sheet number and title, then the markup list. Footer on every page.

## Footer

`Markup aid - not a design review or approval. Draft for professional
review - not a professional determination. Not affiliated with Bluebeam.`

## Hand-over checks

1. Page count and sheet list match the source PDF; OCR'd and unreadable
   pages are listed.
2. Palette entries, colors and layers match the firm profile exactly.
3. No `[AGENCY]` or `[no.]` was filled without a cited project source.
4. The file opens offline with no errors and no network calls.
