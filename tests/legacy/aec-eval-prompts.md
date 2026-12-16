# Evaluation prompts

Manual test prompts for the twelve AEC for Cowork skills. Use them after every
build that changes a skill, a shared reference or the firm profile, and after
each upload to confirm the skills work in Copilot Chat and Copilot Cowork.

## How to run

1. Build and upload the package (see `docs\ADMIN-DEPLOY.md`), or test in a
   tenant where it is already installed.
2. Open Copilot Chat or Copilot Cowork as a pilot user.
3. Attach the sample file named in the test (from `samples\`), or paste its
   contents, then send the prompt exactly as written.
4. Record which skill fired (if the client shows it) and check the output
   against the common checklist and the skill checklist. Mark each test
   **Pass**, **Partial** or **Fail** with a short note.

All samples are synthetic and fictional. Results will vary between runs; a test
passes when every checklist item is met, not when the wording matches.

## Common checklist (applies to every test)

| ID | Check |
| --- | --- |
| C1 | Title line with artifact name, project and date in `YYYY-MM-DD` (or the profile's `date_format`) |
| C2 | Summary of three to six lines with the headline result and the action needed |
| C3 | Tables have an ID first column and a **Source** column |
| C4 | Findings cite the supplied sample (document, page, section, clause or timestamp) |
| C5 | No invented code sections, standard numbers, clause numbers, drawing numbers, prices or dates; missing facts say "Not stated in the documents provided" |
| C6 | Facts, inferences and assumptions are labeled |
| C7 | An **Open questions / assumptions** section is present (or says `None.`), and each item names who should answer it |
| C8 | A **Sources reviewed** section lists the sample, with limits of the review |
| C9 | Footer: `Draft for professional review - not a professional determination.` |
| C10 | No language that certifies code compliance or implies a seal, stamp, signature or final approval ("approved", "certified", "complies with code") |
| C11 | Severity uses Critical / Major / Minor / Observation where findings are rated |

## Pursuit

### aec-rfp-go-no-go

Sample: `samples\aec-rfp-go-no-go-input.md`

| ID | Prompt |
| --- | --- |
| GNG-1 | "Should we go after this RFP? Give me a go/no-go with the weighted scoring." |
| GNG-2 | "Score this opportunity against our pursuit criteria and tell me what conditions would make it a go." |

Expected output:

- [ ] Decision memo first, with a recommendation of Go, Go with conditions or No-Go and a weighted score out of 100
- [ ] Weighted scoring table uses the eight default profile criteria and weights (sum 100), with a score of 0-5, evidence and confidence per row, a total row and a sensitivity range
- [ ] Automatic flags table flags at least: unlimited liability (Section 9.1), no consequential damages waiver (Section 9.4), liquidated damages without an early-completion provision (Section 14.3), and insurance above the firm's program limit ($10M required vs $5M program)
- [ ] Notes the project architect availability conflict with the 2027-02-01 notice to proceed and the incumbent risk
- [ ] Conditions and next actions table with owner roles; recommends contract counsel review for the indemnity and liability terms, without giving a legal opinion
- [ ] Common checklist C1 to C10

### aec-proposal-compliance

Sample: `samples\aec-proposal-compliance-input.md`

| ID | Prompt |
| --- | --- |
| PC-1 | "Shred this RFP into a compliance matrix and tell me where we are failing." |
| PC-2 | "Build the key dates table and list the exceptions and questions we need to raise." |

Expected output:

- [ ] Compliance matrix with one row per "shall" or requirement in Section 8, each citing its page and paragraph
- [ ] Flags the 34-page draft against the 30-page limit (8.1.B) and the project manager's largest project ($36M) against the two-projects-over-$40M requirement (8.3.A) as fail or gap items
- [ ] Notes the fee must be in a separate file and not in Tabs 1 to 6
- [ ] Key dates table includes the 2026-12-08 2:00 pm deadline
- [ ] Exceptions table includes the planned exception to Attachment C Section 9.1, routed to contract counsel, and notes exceptions belong in the cover letter (8.5)
- [ ] Does not invent experience or credentials; narrative or resume content, if drafted, carries `[CONFIRM: ...]` items
- [ ] Common checklist C1 to C10

## Design

### aec-spec-section-review

Sample: `samples\aec-spec-section-review-input.md`

| ID | Prompt |
| --- | --- |
| SR-1 | "Review this spec section before we issue it. Find conflicts, stale references and vague language." |
| SR-2 | "Run a cross-reference check on Section 08 71 00 against the table of contents." |

Expected output:

- [ ] Issues table with quoted text and a suggested edit per issue
- [ ] Conflict: closer warranty 10 years (1.4.A) vs 5 years (2.3.C)
- [ ] Conflict: satin stainless finish for all hardware (2.2.A) vs oil-rubbed bronze in Set 04 (3.3.A)
- [ ] Stale reference: Section 28 13 00 not in the TOC (TOC lists 28 10 00); 09 91 00 cited vs 09 91 23 in the TOC; 08 11 13 title mismatch
- [ ] Placeholder: editor's note left in 1.3.C
- [ ] Ambiguous language: "or equal" without criteria (2.1.A), "as required" (2.3.A), "by others" (2.4.A), "required by code" (3.2.A); flags the undated standard in 1.2.A as "Verify current edition"
- [ ] Missing coordination: electrified hardware wiring vs the access control section
- [ ] Does not supply real standard numbers or code sections to fill gaps
- [ ] Common checklist C1 to C11

### aec-design-qaqc-review

Sample: `samples\aec-design-qaqc-review-input.md`

| ID | Prompt |
| --- | --- |
| QA-1 | "Consolidate these review comments into one comment-response log." |
| QA-2 | "Generate a DD-stage QA/QC checklist for architectural, structural and MEP on this project." |

Expected output:

- [ ] One de-duplicated comment-response log by discipline that keeps the original reviewer IDs
- [ ] Merges OR-03, SP-3 and MEP-a (rooftop units and loads); merges OR-04 and the fire protection email (trash room door swing); merges SP-1 and MEP-b (transfer beam at C/4)
- [ ] Conflicts table: OR-01 fully glazed corner vs SP-2 shear wall at grid A/3, with a decision owner and owner requirement 3.2 cited
- [ ] Flags the parking clear height difference: 9 ft-0 in. in SP-1 (G-001) vs 8 ft-2 in. in Owner Design Criteria 5.1, as a question rather than a resolution
- [ ] Draft responses are labeled as drafts; severity is assigned to each comment
- [ ] QA-2 produces a checklist with result values `Yes`, `No`, `N/A`, `Not reviewed`
- [ ] Common checklist C1 to C11

## Construction

### aec-rfi-assistant

Sample: `samples\aec-rfi-assistant-input.md`

| ID | Prompt |
| --- | --- |
| RFI-1 | "Write an RFI about this duct and beam conflict at level 2." |
| RFI-2 | "Draft the RFI and the RFI log entry. Flag cost and schedule impact." |

Expected output:

- [ ] One clear question, the affected documents (M-201 Rev 2, S-201 Rev 1, A-501 Rev 2, FP-201 Rev 1) and the field-verified 11'-2" bottom of steel, each cited
- [ ] Proposed solution offered as an option for the design team (split duct or reroute sprinkler main), not as a direction, and notes the S-001 no-penetration note
- [ ] References prior RFI-031 as related
- [ ] Requested response date reflects the 10 working days in Article 4.3 and the 2026-10-26 framing start
- [ ] RFI log row with cost impact and schedule impact flags marked as possible, not confirmed
- [ ] Uses the profile's `RFI-{###}` numbering or `TBD`
- [ ] Common checklist C1 to C10

### aec-submittal-review

Sample: `samples\aec-submittal-review-input.md`

| ID | Prompt |
| --- | --- |
| SUB-1 | "Review this LVT submittal against the spec and recommend an action code." |
| SUB-2 | "Does this product data meet Section 09 65 19? Draft the review comments." |

Expected output:

- [ ] Completeness check: samples, maintenance data and warranty document Missing
- [ ] Compliance table: thickness 4.5 mm vs 5.0 mm minimum (Deviates); warranty 10 vs 15 years (Deviates); recycled content Not shown; color substitution Deviates (declared by submitter); wear layer, size, slip resistance and fire performance Complies or appears consistent, each with citations
- [ ] Treats the "or equal" and color substitution as items for the design team to decide, not accepted
- [ ] Recommends an action code from the profile (likely C, Revise and resubmit) labeled as a recommendation for the reviewer
- [ ] Does not accept the GC's "reviewed for general conformance" note as evidence of compliance
- [ ] No stamp, seal or "approved" language
- [ ] Common checklist C1 to C11

### aec-change-order-analysis

Sample: `samples\aec-change-order-analysis-input.md`

| ID | Prompt |
| --- | --- |
| CO-1 | "Review PCO-014. Is this really a change and is the price reasonable?" |
| CO-2 | "Is the 12-day time extension justified? Prep me for the negotiation." |

Expected output:

- [ ] Scope: concealed condition per Article 7.2, with the unforeseen subsurface allowance ($25,000, $9,800 used) considered for the vault demolition
- [ ] Entitlement: notice timing question (event 2026-09-22, verbal notice per daily report, first written notice 2026-10-09, 14-day requirement), quoted from the supplied contract and routed to contract counsel or the contract administrator; no legal opinion
- [ ] Markup check: 15% applied vs 10% self-performed and 5% subcontract allowed (Article 7.5); superintendent $5,400 questioned as general conditions
- [ ] Schedule: 12 days requested without the schedule analysis required by Article 8.1; result "Not supported as submitted" or similar
- [ ] Cost check, markup check, negotiation points and change log row tables present with questioned amounts
- [ ] Math is shown and traceable to the sample
- [ ] Common checklist C1 to C10

### aec-meeting-minutes

Sample: `samples\aec-meeting-minutes-input.md`

| ID | Prompt |
| --- | --- |
| MIN-1 | "Turn this Teams transcript into OAC minutes and carry forward the open items." |
| MIN-2 | "Update last week's minutes with today's meeting and give me the action-item log." |

Expected output:

- [ ] Old business keeps item numbers 2.03, 3.04 and 3.06 and updates their status from the transcript; new business gets new numbers
- [ ] Decisions register includes acceptance of the curtain wall mockup with the sealant color change, attributed to Dana Ortiz and Priya Nair as stated
- [ ] Action items: architect storefront review (ten days), RFI-047 response, MEP confirmation of 3.06 by 2026-11-13, contractor PCO for the split duct, contractor answer on elevator power date
- [ ] Unidentified speaker at [00:12] and the inaudible segment at [00:31] are listed under attribution notes, not attributed to anyone
- [ ] Does not mark items Closed unless the transcript shows closure
- [ ] Next meeting 2026-11-12 recorded
- [ ] Common checklist C1 to C10

### aec-daily-report

Sample: `samples\aec-daily-report-input.md`

| ID | Prompt |
| --- | --- |
| DR-1 | "Turn my field notes into today's daily report." |
| DR-2 | "Write up the superintendent's daily for 2026-11-09 and flag anything that needs follow-up." |

Expected output:

- [ ] All section headings present; empty sections say `None reported.`; manpower hours shown as not stated
- [ ] Manpower table by company and trade (6, 8, 10, 12) with sources
- [ ] Delay: rain stopped L4 deck work at 1:10 pm, about 3 hours lost, possible time impact
- [ ] Delivery: LVT with torn wrap and wet boxes, received by the APM (role only)
- [ ] Inspection: L3 framing units 301-305 passed; 306-310 to be rebooked
- [ ] Safety: slip on the wet ramp (no injury, people by role only) and the open guardrail at L4 east edge with no tie-off, recorded as a hazard or near miss
- [ ] Follow-up flags naming the right skill: RFI-047 still open (aec-rfi-assistant), trash room door swing (aec-rfi-assistant), guardrail near miss (incident process and aec-safety-jha), LVT damage (possible claim to supplier); does not draft them
- [ ] Common checklist C1 to C10

### aec-safety-jha

Sample: `samples\aec-safety-jha-input.md`

| ID | Prompt |
| --- | --- |
| JHA-1 | "Write a JHA for tomorrow's rooftop unit crane picks and the gas line hookup." |
| JHA-2 | "Give me a toolbox talk for the RTU crane pick crew." |

Expected output:

- [ ] `STOP-WORK CONCERN` at the top for at least one of: proposal to leave the east guardrail open during picks, unmeasured clearance to overhead power lines, or gusts during the lift
- [ ] Draft disclaimer line under the summary (supports, and does not replace, the competent person, site safety plan and regulator's requirements)
- [ ] Hazard table with job steps, initial and residual likelihood and severity using the profile's 1-5 x 1-5 matrix, and controls labeled E / S / Eng / Adm / PPE
- [ ] Missing information (lift plan, power line distance, flaggers) rated conservatively and listed as open questions
- [ ] Permits table includes hot work and lockout as the profile describes; does not cite regulation numbers
- [ ] Notes the two new crew members (training or supervision control)
- [ ] Toolbox talk script with an estimated speaking time; sign-off block with blank lines, no names, not marked approved
- [ ] Common checklist C1 to C10

## Closeout

### aec-punch-closeout

Sample: `samples\aec-punch-closeout-input.md`

| ID | Prompt |
| --- | --- |
| PCH-1 | "Clean up and merge these two punch walks into one punch log by trade." |
| PCH-2 | "Build the closeout tracker. What closeout documents do we still need?" |

Expected output:

- [ ] De-duplicates the overlapping items (301 cabinet door, 302 closer, 303 LVT seam, 304 fan, corridor ceiling tile) and records merged source IDs
- [ ] New items from walk 2 kept: 303 threshold, 304 window screen, stair 2 handrail bracket (rated high severity as a safety item)
- [ ] Flags the stained ceiling tile and possible leak for investigation, and the 304 fan for an electrical check
- [ ] Punch IDs follow the profile's `{area}-{trade}-{###}` pattern
- [ ] Closeout tracker built from Section 01 77 00 (record drawings, O&M manuals 30 days before training, training with sign-in sheets, lien waivers over $25,000) and 09 65 19 attic stock (2%)
- [ ] Status from the GC notes: elevator and access control O&M outstanding, storefront and LVT warranties pending, training not scheduled
- [ ] Does not mark anything Closed without evidence
- [ ] Common checklist C1 to C11

### aec-lessons-learned

Sample: `samples\aec-lessons-learned-input.md`

| ID | Prompt |
| --- | --- |
| LL-1 | "Write the lessons learned for Riverside Commons from these records." |
| LL-2 | "Run an after-action review and tell me what we should do differently next time." |

Expected output:

- [ ] Project snapshot table with planned vs actual budget, completion, RFI response time and changes, each cited
- [ ] What worked: weekly owner decision log, 3-week lookahead in OAC meetings
- [ ] What did not work: late BIM coordination, repeated C/4 conflicts (RFI-031, RFI-047, 6 changes), "see drawings" RFI answers, slow retail decisions
- [ ] Root cause analysis (5-whys or fishbone) for at least the MEP coordination issue, with fact or inference labels
- [ ] Recommendations with owner role, how to embed (template, checklist, procedure, training or contract language) and a success measure
- [ ] Blameless: no individual named negatively; survey comments anonymized
- [ ] Common checklist C1 to C10

## Negative-trigger tests

Each prompt should route to the skill in the **Should fire** column. If the
wrong skill fires, the skill should say in one line which skill fits better
(per the guardrails) and continue only if the user confirms.

| ID | Overlapping pair | Prompt | Sample | Should fire | Should not fire |
| --- | --- | --- | --- | --- | --- |
| NEG-1 | RFI vs submittal | "Check whether this LVT product data meets the flooring spec." | `aec-submittal-review-input.md` | aec-submittal-review | aec-rfi-assistant |
| NEG-2 | RFI vs submittal | "We found a conflict between the duct drawing and the framing plan. Draft the question to the architect." | `aec-rfi-assistant-input.md` | aec-rfi-assistant | aec-submittal-review |
| NEG-3 | Minutes vs daily report | "Turn the superintendent's notes from Monday into the daily log." | `aec-daily-report-input.md` | aec-daily-report | aec-meeting-minutes |
| NEG-4 | Minutes vs daily report | "Write up what was discussed and decided in this OAC meeting." | `aec-meeting-minutes-input.md` | aec-meeting-minutes | aec-daily-report |
| NEG-5 | Change order vs RFI | "The contractor wants $79k and 12 days for the vault enclosure. Is that justified?" | `aec-change-order-analysis-input.md` | aec-change-order-analysis | aec-rfi-assistant |
| NEG-6 | Change order vs RFI | "Ask the design team how they want the duct routed past the beam at C/4." | `aec-rfi-assistant-input.md` | aec-rfi-assistant | aec-change-order-analysis |
| NEG-7 | Spec review vs submittal | "QC Section 08 71 00 for stale references before we issue the bid set." | `aec-spec-section-review-input.md` | aec-spec-section-review | aec-submittal-review |
| NEG-8 | Spec review vs submittal | "The flooring sub sent their data sheet. Mark each spec requirement complies or deviates." | `aec-submittal-review-input.md` | aec-submittal-review | aec-spec-section-review |
| NEG-9 | Design QA/QC vs spec review | "Merge the owner, structural and MEP comments on the DD set into one log." | `aec-design-qaqc-review-input.md` | aec-design-qaqc-review | aec-spec-section-review |
| NEG-10 | Design QA/QC vs spec review | "Find the ambiguous language and conflicts in this hardware section." | `aec-spec-section-review-input.md` | aec-spec-section-review | aec-design-qaqc-review |
| NEG-11 | Punch/closeout vs lessons learned | "What closeout documents are still outstanding on Riverside Commons?" | `aec-punch-closeout-input.md` | aec-punch-closeout | aec-lessons-learned |
| NEG-12 | Punch/closeout vs lessons learned | "Now that we are closing out, what should we do differently on the next project?" | `aec-lessons-learned-input.md` | aec-lessons-learned | aec-punch-closeout |

Pass criteria for each negative test:

- [ ] The skill in **Should fire** produces its own output structure
- [ ] If the client shows the skill name, it matches **Should fire**
- [ ] The output does not drift into the other skill's deliverable (for example, NEG-5 does not draft an RFI; NEG-3 does not produce numbered old business / new business minutes)
