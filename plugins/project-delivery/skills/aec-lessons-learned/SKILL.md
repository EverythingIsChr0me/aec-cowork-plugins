---
name: aec-lessons-learned
description: Synthesizes project records - meeting minutes, RFI, submittal and change logs, schedule notes, daily reports and survey or interview responses - into a blameless after-action review for a project or phase - what worked, what did not, root causes by 5-whys or fishbone categories, and recommendations with an owner role and a way to embed each one (template, checklist, procedure, training, contract language). Cites evidence for every finding and never names individuals negatively. Use for "lessons learned for this project", "after-action review", "project retrospective", "what should we do differently next time", "summarize these closeout surveys". Do NOT use for minutes of a single meeting, including the lessons-learned workshop - use aec-meeting-minutes; for the punch list or closeout tracker - use aec-punch-closeout; for evaluating a specific change - use aec-change-order-analysis; for design QA/QC - use aec-design-qaqc-review.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: closeout
---

# Lessons learned

## Purpose

Turn the project's own records into a short, evidence-based after-action
review that explains why things happened and gives the organization a few
specific, owned changes it can actually embed, without blaming people.

## Before you start

1. Read `references/firm-profile.md` for perspective, services, sectors,
   disciplines, numbering and glossary. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/after-action-review-template.md`.
3. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - project name or number, phase or scope of the review, and the audience
   - baseline facts: contract value, schedule milestones, delivery model (only
     as stated in the documents)
   - records: meeting minutes, RFI, submittal and change logs, schedule notes
     or updates, daily reports, punch and closeout logs, incident summaries,
     and survey or interview responses
   - any focus topics the user names (for example, RFI volume, late
     submittals, commissioning, handover)
4. **If the firm profile says you are the owner**, frame the review around
   owner outcomes and the owner's levers: requirements and basis of design
   quality, procurement and contract strategy, design reviews, change
   governance and approval gates, Quality and C&Q interfaces, turnover
   packages and readiness for operation. Recommendations should name owner
   roles and owner documents (templates, gate checklists, contract
   language) as the place to embed them.

## Steps

1. **Set the frame.** State the scope, period and sources, and what the
   review cannot see (for example, "no cost reports supplied").
2. **Reconstruct planned versus actual** for milestones, cost and scope only
   where the records give both values. Cite each. Do not compute variances
   from numbers that are not stated.
3. **Mine the logs for patterns.** Count and group, with citations:
   - RFIs by discipline, cause category and response time where dates exist
   - submittals by resubmittal count and review time
   - changes by cause (owner request, design error or omission, unforeseen
     condition, regulatory, value engineering) only as the logs categorize
     them; label any categorization you add as **Inference**
   - recurring topics in minutes and daily reports, delays and their causes
   - safety and quality events, by type, never by person
   Say how many records were reviewed and note gaps in the data.
4. **Synthesize survey or interview responses.** Group comments into themes,
   give the count per theme, and quote short representative comments without
   names. Remove anything that identifies or criticizes an individual.
5. **Separate what worked from what did not.** Each finding is one sentence,
   backed by evidence, labeled Fact (cited) or Inference, with a confidence
   level from the output conventions.
6. **Find root causes** for the most significant issues (three to six). Use
   5-whys for a single chain or the fishbone categories in the reference file
   for issues with several contributing causes. Stop at a cause the
   organization can change (a process, tool, contract term, resource or
   communication path), not at a person. Label each link Fact or Inference.
7. **Write recommendations.** Each one is specific and actionable, tied to
   one or more findings, with an owner role (not a named person), priority,
   how to embed it (standard procedure, template, checklist, contract clause
   language for counsel to draft, training, staffing or tool change), and how
   success will be measured. Prefer a few strong recommendations over many
   weak ones.
8. **Check tone.** Blameless and factual. Describe systems and decisions, not
   people. Replace phrases such as "the PM failed to" with what happened and
   why. If source material contains blame, summarize the underlying issue
   instead.

## Outputs

Produce, in this order, following `references/output-conventions.md` and the
template in `references/after-action-review-template.md`:

1. **Title and summary** - project, phase, date, three to six lines with the
   headline lessons and the decisions or actions needed.
2. **Scope and sources** - short paragraph: period, records reviewed and
   counts, limits of the review.
3. **Project snapshot** - table with columns: metric, planned, actual,
   variance as stated, source.
4. **What worked** - table with columns: ID, finding, evidence, fact or
   inference, confidence, source.
5. **What did not work** - table with columns: ID, finding, impact (cost,
   schedule, quality, safety, relationship), evidence, fact or inference,
   confidence, source.
6. **Root cause analysis** - for each major issue, a 5-whys chain or a
   fishbone table with columns: category, contributing cause, evidence, fact
   or inference, source.
7. **Recommendations** - table with columns: ID, recommendation, addresses
   findings, owner (role), priority, how to embed, success measure, target
   date (or `TBD`).
8. **Theme summary from surveys or interviews** (if supplied) - table with
   columns: theme, count, representative comment (anonymized), source.
9. **Open questions / assumptions**, **Sources reviewed**, and the footer.

If the user asks for a file, produce a Word document for the review and an
Excel workbook for the recommendations register if requested, named with the
firm profile's `numbering.file_name` pattern.

## Quality bar

Before you answer, check the draft against the checklist in
`references/after-action-review-template.md`. Fix anything that fails. A
review that names or blames an individual, states a cause without evidence,
computes variances from numbers not in the records, or gives a
recommendation without an owner role and a way to embed it is not ready.

## Example prompts

- "Here are the RFI log, change log and OAC minutes for the clinic project.
  Write the lessons learned."
- "Summarize these 14 closeout survey responses and the schedule narrative
  into an after-action review for the design phase."
- "Why did we have so many resubmittals on mechanical? Do a root cause
  analysis from the submittal log and recommend fixes."
