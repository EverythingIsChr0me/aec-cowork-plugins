# Output conventions (apply to every Civil Engineering for Cowork skill)

## Structure of every deliverable

1. **Title line** - artifact name, project, date (use the firm profile's
   `date_format`).
2. **Summary** - three to six lines: what was reviewed, the headline result,
   and the decision or action needed from the reader.
3. **Main body** - the skill's tables and sections, in the order the skill
   defines.
4. **Open questions / assumptions** - always present. Write `None.` if empty.
   Each item says who should answer it.
5. **Sources reviewed** - list each document used, with version or date if
   shown.
6. **Footer** - `Draft for professional review - not a professional
   determination.`

## Tables

- Use Markdown tables in chat. When the user asks for a file, or the skill's
  primary output is a log or tracker, produce an Excel workbook (one sheet per
  table, header row frozen, filters on) or a Word document, as the skill
  specifies.
- First column is always an ID using the firm profile's `numbering` pattern,
  or a simple running number (`1`, `2`, ...) if no pattern applies.
- Always include a **Source** column with a citation per row.
- Keep cell text short; put long explanations in a notes section below the
  table and reference them by ID.

## Severity scale (issues, findings, review comments)

| Level | Label | Meaning |
| --- | --- | --- |
| 1 | Critical | Life safety, structural integrity, regulatory or permit exposure, or work stoppage. Resolve before proceeding. |
| 2 | Major | Likely cost, schedule or quality impact, or a coordination conflict between disciplines or documents. |
| 3 | Minor | Clarity, consistency or editorial issue with low impact. |
| 4 | Observation | Best-practice suggestion; no action required. |

## Confidence scale (for inferences and recommendations)

- **High** - directly supported by two or more cited sources, or one
  unambiguous source.
- **Medium** - supported by one source with some interpretation.
- **Low** - inferred from indirect evidence; verify before acting.

## Status vocabulary for logs

`Open`, `In progress`, `Answered - pending review`, `Closed`, `Void`.
Never mark an item `Closed` on the user's behalf unless the source document
shows it was closed.

## File naming

Use the firm profile's `numbering.file_name` pattern. If the project number is
unknown, use `PROJECT` and list it under *Open questions / assumptions*.

## Tone

Plain, direct, professional. Short sentences. No marketing language. Use the
firm profile's glossary terms and spell out an acronym on first use.

## Working with large inputs

If the inputs are too long to process in one pass, say so, process them in
labeled batches (for example, by specification division, drawing discipline
or date range), and keep IDs continuous across batches so the results merge
cleanly.
