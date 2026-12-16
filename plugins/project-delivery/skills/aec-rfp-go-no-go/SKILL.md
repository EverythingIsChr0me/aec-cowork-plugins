---
name: aec-rfp-go-no-go
description: Parses an RFP or RFQ and scores whether to pursue it against the firm profile - capabilities, staff capacity, client history, competition, schedule, fee and contract risk. Applies the profile's pursuit criteria, weights, threshold and conditional band, checks every automatic flag, and produces a weighted scoring table and a go/no-go decision memo with conditions. For an owner, scores bidder responses side by side, or tests whether to proceed with a project scope or procurement route. Use for "should we go after this RFP", "go/no-go on this RFQ", "bid/no-bid", "score this opportunity", "rank these bidder proposals", "level the bids". Do NOT use for compliance matrices, narratives or resumes - use aec-proposal-compliance; for reviewing bid-package specs - use aec-spec-section-review; for pricing a change - use aec-change-order-analysis; for lessons from past pursuits - use aec-lessons-learned.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: pursuit
---

# RFP go/no-go

## Purpose

Give leadership a fast, defensible pursuit decision: what the solicitation
asks for, how well it fits the firm, what could hurt, and a weighted score
that applies the firm's own criteria the same way every time. The skill
recommends; people decide.

## Before you start

1. Read `references/firm-profile.md`, especially `firm` (perspective,
   services, market sectors, regions), `pursuit` (criteria, weights,
   `go_no_go_threshold`, `conditional_band`, `automatic_flags`, and
   `owner_use` if present), `contracts` and `glossary`. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout.
2. Read `references/go-no-go-scoring-rubric.md` and
   `references/decision-memo-template.md`.
3. Decide the mode from the profile's `firm.perspective` and the request:
   - **Pursuit** - the firm is deciding whether to respond to a solicitation.
   - **Bidder evaluation** (owner) - the owner is scoring responses received.
   - **Project or route decision** (owner) - the owner is testing whether to
     proceed with a scope or which procurement route to use.
   If it is unclear and it changes the answer, ask once.
4. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - the solicitation and every addendum and Q&A issued so far
   - the draft contract or terms and conditions, if included
   - evidence for capability and history: relevant project sheets, prior
     proposals, client correspondence in the user's Microsoft 365 content
   - staff availability or workload (the skill cannot see resourcing systems;
     ask the user)
   - bidder responses (bidder evaluation mode)

## Steps

1. **Extract the key facts.** From the solicitation and addenda, pull client,
   project, location, scope, delivery method, contract form, budget or fee
   basis, key dates (questions due, pre-proposal meeting, submission due,
   interviews, award, notice to proceed, completion), submission format and
   page limits, evaluation criteria and their weights, mandatory
   qualifications, insurance and bonding, and participation goals. Cite each
   one. If an addendum changes a fact, use the latest and cite both.
2. **Screen for pass/fail items first.** Mandatory licenses, registrations,
   prequalification, minimum experience, bonding capacity or a submission
   deadline the firm cannot meet. If a pass/fail item clearly fails, say so at
   the top of the memo; still finish the scoring so the record is complete.
3. **Check the automatic flags.** Test every item in
   `pursuit.automatic_flags` against the contract terms and solicitation.
   Mark each `Triggered`, `Not triggered` or `Cannot determine`, with the
   quoted clause and citation. Summarize what the clause says; do not
   interpret entitlement or liability. Recommend contract counsel review for
   any `Triggered` or `Cannot determine` item.
4. **Score each criterion** in `pursuit.criteria`, in the profile's order and
   with the profile's names and weights, using the 0-5 anchors in the rubric.
   For each score give the evidence, a confidence level, and the source.
   Where there is no evidence, apply the rubric's unknown rule (score 2,
   confidence Low) and add a question for the person who can answer it.
   Never invent past projects, references, staff names or capacity figures.
5. **Calculate the weighted score** exactly as the rubric defines, show the
   arithmetic, and give a sensitivity range: the score if every unknown
   resolved favorably and unfavorably.
6. **Apply the decision bands.** Compare the score with
   `go_no_go_threshold` and `conditional_band`. Apply the rubric's override
   rules for triggered flags and failed pass/fail items. The result is a
   **recommendation** - `Go`, `Go with conditions` or `No-Go` - never a final
   decision.
7. **Write conditions and next actions.** For `Go with conditions`, list each
   condition as something checkable (for example, "Counsel confirms a
   liability cap is negotiable before the questions deadline"), with an
   owner role and a date tied to the solicitation schedule.
8. **Draft the memo** using `references/decision-memo-template.md`.

## If the firm profile says you are the owner

Reframe the work for the owner's side. Follow `pursuit.owner_use` if the
profile provides it.

- **Bidder evaluation.** Score each bidder's response on the profile's
  criteria with the same rubric, one column per bidder. Check the profile's
  automatic flags against each response (exclusions, qualifications,
  substitutions, missing named personnel). Present a ranked shortlist
  recommendation and clarification questions per bidder. Keep each bidder's
  pricing and content within this evaluation; never draft text that reveals
  one bidder's pricing or approach to another. Award is the owner's decision
  under its procurement rules. For a requirement-by-requirement
  responsiveness check, point to aec-proposal-compliance.
- **Project or route decision.** Where the profile's criteria are written for
  bidders, say which criteria apply, propose replacement criteria only as an
  **Assumption** for the user to confirm, and keep the profile's threshold
  and bands. Reference the profile's capital governance gates if present.
- Any item that touches a regulated or quality-critical area named in the
  profile is flagged for the responsible quality function; the skill does
  not decide regulatory impact.

## Outputs

Produce, in this order, following `references/output-conventions.md`:

1. **Decision memo** (one to two pages) using the memo template:
   recommendation, score, flags, top reasons, conditions, next actions.
2. **Key facts table** with columns: ID, item, detail, source.
3. **Weighted scoring table** with columns: ID, criterion, weight, score
   (0-5), weighted points, evidence, confidence, source. Add a total row and
   the sensitivity range below the table. In bidder evaluation mode use: ID,
   criterion, weight, then score and weighted points per bidder, and a notes
   column; put evidence in notes below the table by ID.
4. **Automatic flags table** with columns: ID, flag (profile wording),
   status, quoted clause or evidence, recommended action, source.
5. **Conditions and next actions table** with columns: ID, action or
   condition, owner role, due date, source.
6. **Open questions / assumptions**, **Sources reviewed**, and the footer.

If the user asks for files, produce the memo as a Word document and the
tables as an Excel workbook (sheets: Key facts, Scoring, Flags, Actions),
named with the profile's `numbering.file_name` pattern.

## Quality bar

Before you answer, check:

- Every criterion, weight, threshold and flag comes from the firm profile,
  with the profile's wording. Nothing is hard-coded or renamed.
- The arithmetic is shown and correct; weights that do not total 100 are
  normalized as the rubric says and the fact is stated.
- Every score has evidence and a source, or is marked unknown under the
  rubric rule.
- Contract clauses are quoted and cited by the numbers in the supplied
  document only, and legal questions are routed to counsel.
- The recommendation is labeled as a recommendation, and the override rules
  were applied.

A memo whose score cannot be traced to cited evidence is not ready.

## Example prompts

- "Here's the RFQ for the county library renovation and the draft agreement.
  Go/no-go?"
- "Score this design-build RFP against our pursuit criteria and tell me what
  would have to change for us to bid."
- "We received four proposals for the suite fit-out. Level them on our
  criteria and flag any exclusions."
