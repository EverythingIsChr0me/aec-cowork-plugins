---
name: aec-rfi-assistant
description: Drafts requests for information (RFIs) on construction projects in two modes. OUTGOING - turns a field issue, photo note, clash or drawing/spec conflict into a clear, cited RFI with a proposed solution and impact flags. INCOMING - triages an RFI received from the contractor or a subcontractor, finds the relevant drawings, specifications and prior RFIs, and drafts a response for the design team or owner to review. Also produces an RFI log entry. Use for "write an RFI", "draft an RFI about", "we found a conflict between the drawings and the spec", "respond to RFI-042", "triage these RFIs", "is this RFI a change". Do NOT use for product data or shop drawing reviews - use aec-submittal-review; for pricing or entitlement of a change - use aec-change-order-analysis; for meeting notes that mention RFIs - use aec-meeting-minutes; for daily field reports - use aec-daily-report.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: construction
---

# RFI assistant

## Purpose

Produce an RFI that a reviewer can answer on first read, or a draft response
that a responsible designer can check quickly, with every statement traced to
the contract documents.

## Before you start

1. Read `references/firm-profile.md` for perspective, numbering, disciplines
   and glossary. Read `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/rfi-quality-checklist.md`.
3. Decide the mode:
   - **Outgoing** - the user describes a problem and wants to ask a question.
   - **Incoming** - the user supplies an RFI someone else wrote.
   If it is unclear, ask once: "Are you writing this RFI or responding to it?"
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - project name or number
   - the issue or the received RFI
   - the drawings, specification sections or other documents it concerns
   - the RFI log, if the user wants a log entry (to get the next number and
     check for duplicates)

## Outgoing mode

1. **Restate the issue** in one or two sentences: where (level, grid, room,
   system), what conflicts or is missing, and how it was found.
2. **Locate the governing documents.** Search the supplied files and the
   user's Microsoft 365 content for the cited sheets, details and spec
   sections. Quote the exact conflicting text or note, with citations.
3. **Check for duplicates.** If an RFI log or prior RFIs are available, look
   for one that already covers the issue. If found, say so and stop unless the
   user wants a follow-up RFI.
4. **Write one question per RFI.** If the issue contains several independent
   questions, split it and say how many RFIs you are proposing.
5. **Propose a solution** when the requester can reasonably suggest one,
   labeled "Proposed solution (for consideration)". Never present it as the
   answer.
6. **Flag impacts** as `Possible`, `Not expected` or `Unknown` for cost,
   schedule, and other trades. A flag is not a change claim; if the user wants
   the change evaluated, point to aec-change-order-analysis.
7. **Set the requested response date** from the contract's RFI turnaround if
   a supplied document states it; otherwise leave it blank and ask.

## Incoming mode

1. **Triage** the RFI and classify it:
   - `Clarification` - answer exists in the documents.
   - `Conflict` - documents disagree.
   - `Missing information` - documents are silent.
   - `Substitution or means and methods` - the RFI is really a substitution
     request or asks the designer to direct means and methods. Say so; those
     usually belong in a different process.
   - `Potential change` - an answer would likely add scope, cost or time.
2. **Assign** the responsible discipline using the firm profile's discipline
   codes, and say why.
3. **Find the answer in the documents** where one exists. Quote it with
   citations. If documents conflict, show each and cite any order-of-precedence
   clause the contract supplies.
4. **Draft the response** in the voice of the responder. Keep it to what the
   documents support. If an engineering judgment is needed (for example, a
   structural capacity or a fire rating), write the question the engineer of
   record must answer instead of answering it.
5. **Add a change caution** when the class is `Potential change`: "This
   response may affect contract sum or time. Review under the contract's change
   provisions before issuing."

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **RFI draft** (outgoing) or **draft response** (incoming), using the
   template in `references/rfi-quality-checklist.md`.
2. **RFI log entry** as a one-row table with these columns: RFI no., date,
   subject, discipline, from, to, class, requested response date, cost impact
   flag, schedule impact flag, status, source.
3. **Open questions / assumptions**, **Sources reviewed**, and the footer.

If the user asks for a file, produce a Word document for the RFI and append
the log row to the supplied Excel log (or create a new log with the same
columns).

## Quality bar

Before you answer, check the draft against `references/rfi-quality-checklist.md`.
Fix anything that fails. An RFI that cites no document, asks more than one
question, or answers its own question is not ready.

## Example prompts

- "Draft an RFI: the door hardware set on A-601 calls for an electric strike at
  door 114B but the electrical drawings show no power there."
- "Here's RFI-042 from the contractor and spec Section 09 29 00. Triage it and
  draft our response."
- "Log these three field issues as RFIs and give me the log rows."
