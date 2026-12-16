# JHA template and hazard prompt list

## Checklist (every JHA must pass)

- [ ] `STOP-WORK CONCERN` line at the top if any imminent-danger condition
      was described.
- [ ] Steps are sequential, start with a verb, and cover setup through
      cleanup. Assumed steps are labeled **Assumption**.
- [ ] Every step has at least one hazard or the note "No significant hazard
      identified - competent person to confirm".
- [ ] Initial and residual risk use the firm profile `safety.risk_matrix`.
      Missing information is rated conservatively and flagged.
- [ ] Controls are labeled by hierarchy level and higher levels are
      considered first. PPE-only control of a high risk is explained and
      flagged.
- [ ] Residual risk is never lower than the controls justify, and never
      lowered to fit the schedule.
- [ ] Permits are drawn from the firm profile `safety` section and supplied
      documents, each with its trigger.
- [ ] Requirements are cited only from supplied documents. No invented
      regulation, standard or section numbers. No "complies with" language.
- [ ] Emergency contacts and locations are placeholders unless supplied.
- [ ] Toolbox talk fits the profile's `toolbox_talk_length` and states
      STOP-WORK authority.
- [ ] Competent-person disclaimer line, sign-off block (blank), Open
      questions / assumptions, Sources reviewed and footer present.
- [ ] Owner perspective (if the profile says owner): framed as a draft for
      the contractor to adopt or an owner's review; owner site rules added.

## Hierarchy of controls labels

| Label | Level | Examples of the kind of control (verify on site) |
| --- | --- | --- |
| E | Elimination | Prefabricate off site; relocate work to grade; de-energize and remove the source |
| S | Substitution | Lower-hazard product or method; smaller or lighter components; wet methods instead of dry |
| Eng | Engineering | Guardrails, covers, shoring or trench boxes, local exhaust, interlocks, barricades, ground-fault protection |
| Adm | Administrative | Permits, sequencing, exclusion zones, spotters, training, inspections, signage, rotation |
| PPE | Personal protective equipment | Hard hat, eye and face, hearing, gloves, respiratory, fall arrest, high-visibility, gowning |

## Risk rating

Use the firm profile `safety.risk_matrix` exactly. If the profile gives
likelihood 1-5 x severity 1-5 with bands, show L, S, the product and the
band (for example, `4 x 4 = 16 High`). When unsure between two values, use
the higher one and add an open question.

## Hazard prompt list (use as a checklist, not a citation)

- **Falls** - leading edges, floor openings, roofs, ladders, scaffolds, aerial
  lifts, stairs, uneven ground, slips and trips.
- **Struck by / caught between** - suspended loads, falling objects, moving
  equipment, vehicles and backing, rotating parts, pinch points, trench
  collapse, material stacking.
- **Electrical** - energized circuits, temporary power, cords, overhead or
  buried lines, stored energy, arc flash.
- **Hazardous energy** - mechanical, hydraulic, pneumatic, thermal, chemical,
  gravity, steam or pressurized systems needing isolation.
- **Excavation and ground** - cave-in, utilities, spoil placement, water,
  access and egress, adjacent foundations.
- **Confined or enclosed spaces** - oxygen deficiency or enrichment, toxic or
  flammable atmospheres, engulfment, entry and rescue.
- **Hot work and fire** - cutting, welding, grinding, torch work, combustibles,
  fire watch, detection or suppression impairment.
- **Lifting and rigging** - crane or hoist capacity, ground bearing, rigging
  inspection, signal person, swing radius, wind.
- **Health hazards** - silica and other dusts, fumes, solvents, lead or
  asbestos in existing buildings, noise, vibration, heat and cold stress,
  ergonomics and manual handling.
- **Chemical and process** - process lines and line breaks, pressurized gases,
  cryogens, corrosives, biological or potent compound residues in existing
  facilities.
- **Tools and equipment** - powder-actuated tools, saws, grinders, guards,
  pre-use inspection.
- **Environment and site** - weather, lighting, housekeeping, access routes,
  public interface, traffic control, night work.
- **Occupied or operating areas** - occupants, patients, students, production
  operations, alarms and life-safety system impairment, infection or
  contamination control, protection of operating equipment.
- **Human factors** - fatigue, new or short-service workers, language,
  simultaneous operations, schedule pressure.

## Permit and special requirement triggers (confirm against the profile)

| Permit or requirement | Typical trigger |
| --- | --- |
| Hot work | Open flame, welding, cutting, grinding, or spark-producing work outside a designated area |
| Confined space entry | Entry into a space with limited entry or exit not designed for occupancy |
| Energy isolation / LOTO | Work on or near equipment or systems that could energize, start or release stored energy |
| Line break | Opening a pipe, vessel or duct that held or may hold a process fluid, gas or pressure |
| Excavation | Ground disturbance, trenching or penetrating below grade or slab |
| Lift plan | Crane or hoist lifts, especially over people, occupied areas or near capacity |
| Work at height | Work where a fall hazard exists and no permanent protection is in place |
| System impairment | Taking fire alarm, sprinkler or other life-safety systems out of service |
| Area work permit | Work in or adjacent to operating, occupied or controlled areas, per the profile's site rules |

## JHA template

```
[STOP-WORK CONCERN: only if applicable]

JOB HAZARD ANALYSIS (DRAFT)
JHA no.:        [running no. or TBD]        Revision: [0]
Project:        [name / number]
Activity:       [short description]
Location:       [building / level / area]
Planned date:   [YYYY-MM-DD or TBD]
Crew / trades:  [count and trades as stated]
Equipment:      [as stated]
Prepared by:    [role]
Competent person: [placeholder - name and role to be entered on site]

Summary
[3-6 lines]
This JHA is a draft that supports, and does not replace, the competent
person, the site safety plan and the regulator's requirements. It must be
reviewed and adjusted on site before use.

Hazard analysis
| Step | Job step | Hazard | L | S | Initial risk | Controls (E / S / Eng / Adm / PPE) | L | S | Residual risk | Responsible role | Source |

Permits and special requirements
| ID | Permit or requirement | Trigger | Issued by (role) | Required before step | Source |

PPE, inspections and training
| ID | Item | Type | Applies to steps | Verified by (role) | Source |

Emergency and STOP-WORK
- Any worker may stop work when a hazard is uncontrolled or conditions
  change. Work resumes only after the competent person reviews the hazard.
- Rescue plan: [needed for which steps; method to be confirmed]
- Emergency contacts and assembly point: [placeholders]

Review and sign-off (blank until completed on site)
Competent person (role): ________________  Date: ________
Crew acknowledgment: name / company / signature / date

Open questions / assumptions
Sources reviewed
Draft for professional review - not a professional determination.
```

## Toolbox talk template (about 5 minutes, 600-750 words spoken)

```
TOOLBOX TALK: [Topic]       Est. time: [5] minutes
Project / area: [ ]          Date: [ ]       Led by: [role]

1. Why this matters today (30 seconds)
   [What we are doing and what could go wrong, in plain words.]

2. Top hazards and how we control them (3 minutes)
   - Hazard 1: [ ] -> Control: [ ]
   - Hazard 2: [ ] -> Control: [ ]
   - Hazard 3: [ ] -> Control: [ ]

3. Stop-work authority (30 seconds)
   "If anything changes or doesn't look right, stop and call the competent
   person. Nobody will be faulted for stopping work for safety."

4. Discussion questions (1 minute)
   - [ ]
   - [ ]

5. Close
   Sign the attendance sheet. Questions go to [role].
```
