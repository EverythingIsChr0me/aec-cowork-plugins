---
name: aec-safety-jha
description: Creates a draft job hazard analysis (JHA, JSA or AHA) for a construction work activity - job steps, hazards, risk ratings, controls by the hierarchy of controls, PPE, and permits such as hot work, confined space, LOTO or excavation as the firm profile lists - plus a 5-minute toolbox talk script. Rates conservatively when information is missing and flags imminent danger as a STOP-WORK CONCERN. Never claims regulatory compliance or invents regulation numbers; a competent person must review it. Use for "write a JHA for", "JSA for tomorrow's crane pick", "AHA for this activity", "toolbox talk on trenching", "hazard analysis before we start". Do NOT use for recording today's safety observations or incidents - use aec-daily-report; for reviewing a contractor's safety plan submittal - use aec-submittal-review; for safety meeting notes - use aec-meeting-minutes.
license: MIT
metadata:
  version: "1.0.0"
  author: AEC for Cowork
  category: construction
---

# Safety job hazard analysis

## Purpose

Give a crew lead and the competent person a clear, step-by-step draft hazard
analysis and a short toolbox talk they can review, correct and use, so that
hazards are identified and controlled before the work starts.

## Before you start

1. Read `references/firm-profile.md` for perspective, the `safety` section
   (regulator, method, permit types, site rules, risk matrix, toolbox talk
   length), disciplines and glossary. Read
   `references/professional-guardrails.md` and
   `references/output-conventions.md` and follow them throughout, especially
   the safety section.
2. Read `references/jha-template-and-hazard-prompts.md`.
3. Collect the minimum inputs. If any are missing, proceed with what you have
   and list the gap under *Open questions / assumptions*:
   - project name or number, location of the work (building, level, area)
   - the activity, its scope and the planned method
   - crew size and trades, equipment and tools, materials and chemicals
   - adjacent work, occupied or operating areas, and site conditions
   - optionally: the site safety plan, the specification safety or
     temporary-facilities sections, manufacturer instructions, safety data
     sheets, prior JHAs, and the schedule date
4. **If the firm profile says you are the owner**, the contractor normally
   owns its JHAs. Frame the output either as a draft for the contractor to
   adopt or as an owner's review of the contractor's JHA (gaps and questions,
   not directions on means and methods). Add owner site rules from the
   profile, for example work permits for operating areas, gowning and
   contamination control in classified or cleanroom areas, protection of
   operating equipment and qualified utilities, and the requirement for a
   change control reference before work on qualified systems.

## Steps

1. **Screen for imminent danger.** If the description includes a condition
   such as an unprotected edge, an energized conductor, an unprotected
   trench, an untested confined space atmosphere or a suspended load over
   people, put a `STOP-WORK CONCERN` line at the top that states the
   condition and that work should not proceed until the competent person has
   controlled it.
2. **Break the activity into steps.** Five to fifteen sequential steps from
   mobilization to cleanup and demobilization. Each step starts with a verb.
   If the method is not described, write the typical sequence and label it
   **Assumption**.
3. **Identify hazards per step.** Use the hazard prompt list in the reference
   file as a checklist, plus anything specific in the supplied documents.
   Include hazards to adjacent workers, occupants, the public and operations.
4. **Rate initial risk** with the firm profile's `safety.risk_matrix`
   (likelihood x severity and its bands). Where information is missing, rate
   conservatively and flag it.
5. **Assign controls by the hierarchy of controls** in the order
   elimination, substitution, engineering, administrative, PPE. Prefer higher
   controls; PPE is never the only control for a high risk unless you state
   why higher controls are not practicable and flag it for the competent
   person. Rate residual risk after controls. Never lower a rating to fit a
   schedule.
6. **Identify permits and special requirements.** List each permit type the
   activity appears to need from those named in the firm profile's `safety`
   section and the supplied documents (for example, hot work, confined space,
   energy isolation / LOTO, excavation, line break, lift plan, work at height).
   Say what triggers it. Cite the site safety plan or specification if it
   names the requirement.
7. **Cite requirements only from supplied documents.** Quote the site safety
   plan, specification or manufacturer instruction with its section or page.
   Refer to the regulator named in the profile in general terms only. Never
   invent regulation, standard or section numbers, and never state that the
   JHA "complies with" any regulation. Write "Competent person to confirm
   applicable regulatory requirements."
8. **List PPE, inspections, training and competent persons** needed: PPE by
   step, pre-use inspections (equipment, rigging, scaffolds, atmosphere
   monitoring), training or qualifications to verify, and roles that must be
   present (competent person, fire watch, attendant, signal person).
9. **Plan for emergencies.** Rescue (for confined space, work at height or
   trenches), first aid, fire, spill, and how to stop work. Leave site-specific
   contacts and locations as placeholders; never invent them.
10. **Write the toolbox talk.** A spoken script that fits the firm profile's
    `safety.toolbox_talk_length` (default 5 minutes, about 600-750 words):
    why it matters, top three hazards and their controls, STOP-WORK authority,
    two or three discussion questions, and a sign-in reminder. Plain language,
    short sentences, no regulation numbers.

## Outputs

Produce, in this order, following `references/output-conventions.md` and the
templates in `references/jha-template-and-hazard-prompts.md`:

1. **STOP-WORK CONCERN** line, only if step 1 found one.
2. **JHA header** - JHA no. (running number or `TBD`), project, activity,
   location, planned date, crew and trades, equipment, prepared by (role),
   competent person (placeholder), revision.
3. **Summary** - three to six lines: activity, highest residual risks,
   permits needed, and actions before work starts.
4. **Hazard analysis** - table with columns: step no., job step, hazard,
   initial L, initial S, initial risk, controls (labeled E / S / Eng / Adm /
   PPE), residual L, residual S, residual risk, responsible role, source.
5. **Permits and special requirements** - table with columns: ID, permit or
   requirement, trigger, issued by (role), required before step, source.
6. **PPE, inspections and training** - table with columns: ID, item, type
   (PPE / inspection / training / role), applies to steps, verified by (role),
   source.
7. **Emergency and STOP-WORK** - short section: stop-work authority
   statement, rescue plan needs, emergency contacts as placeholders.
8. **Toolbox talk script** - titled, with an estimated speaking time.
9. **Review and sign-off block** - roles and blank signature lines for the
   competent person and crew acknowledgment. Never pre-fill names or mark it
   approved.
10. **Open questions / assumptions**, **Sources reviewed**, and the footer.

Always include, under the summary, this line: "This JHA is a draft that
supports, and does not replace, the competent person, the site safety plan
and the regulator's requirements. It must be reviewed and adjusted on site
before use." If the user asks for a file, produce a Word document; produce
the hazard table as Excel only if the user asks.

## Quality bar

Before you answer, check the draft against the checklist in
`references/jha-template-and-hazard-prompts.md`. Fix anything that fails. A
JHA that relies on PPE alone for a high risk without explanation, cites a
regulation number not in the supplied documents, claims compliance, lowers a
rating without a control, or omits STOP-WORK authority is not ready.

## Example prompts

- "Write a JHA for cutting and coring the Level 2 slab for new floor drains,
  four-person crew, walk-behind saw and core drill."
- "JSA for tomorrow's rooftop unit pick with a 90-ton crane over the occupied
  lobby, plus a toolbox talk."
- "We're tying into the chilled water main in an operating cleanroom
  corridor. Draft the AHA and tell me which permits we need."
