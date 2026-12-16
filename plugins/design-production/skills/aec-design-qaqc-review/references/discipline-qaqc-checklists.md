# Discipline QA/QC checklists by design stage

General practice to guide what to check. It is not a project requirement and
it is not a code checklist. Tailor every list to the project, cite any firm
or owner standard added, and write code or regulatory items as prompts for
the responsible professional ("Confirm with ... that ...").

## Stages

Use the stage names in the contract or firm standards if supplied, and map
them to these generic stages. State the mapping as an assumption if not
documented.

| Tag | Generic stage | Typical intent |
| --- | --- | --- |
| SD | Concept / schematic | Program, massing, systems options, basis of design, budget check |
| DD | Design development | Systems selected and sized, coordinated layouts, outline specs |
| CD | Construction documents | Complete, coordinated drawings and specs for pricing and permit |
| IFC | Issue for bid or construction | Addenda, permit comments and final coordination incorporated |

Each item below is tagged with the earliest stage it applies to; it carries
forward to later stages unless marked otherwise.

## G - General and cross-discipline (all projects)

- [SD] Scope, program and owner requirements documents identified; changes
  since the last stage listed.
- [SD] Basis of design narrative per discipline exists and matches the
  current design.
- [SD] Cost estimate or budget check aligned with the stage design.
- [DD] Prior-stage comments all have a response; open items carried forward.
- [DD] Drawing index and spec table of contents agree with the issued set.
- [DD] Grids, levels, room names and numbers consistent across disciplines.
- [DD] Long-lead items identified for procurement planning.
- [CD] Title blocks, revision clouds, issue dates and stage stamps correct.
- [CD] Every specification section referenced on drawings exists, and every
  section has corresponding drawn work where applicable.
- [CD] Clash or overlay review of structure, ductwork, piping, conduit,
  ceilings and equipment completed in congested areas.
- [CD] Penetrations of rated assemblies identified and assigned.
- [CD] Delegated-design items listed with performance criteria.
- [CD] Responsible professional has confirmed applicable code, accessibility
  and energy reviews for their discipline.
- [IFC] Permit, addenda and bid-question responses incorporated and logged.

## A - Architectural

- [SD] Program areas reconciled to the space program; adjacencies shown.
- [SD] Life safety concept (egress, separations) outlined for the
  responsible professional to confirm.
- [DD] Wall, floor, roof and ceiling types defined; ratings indicated where
  required by the design.
- [DD] Door, window and room finish schedules started; hardware intent set.
- [DD] Accessible routes and clearances shown for designer confirmation.
- [CD] Wall sections and details cover every envelope condition and
  transition.
- [CD] Reflected ceiling plans coordinated with lighting, diffusers,
  sprinklers and access panels.
- [CD] Schedules complete; every door, window and room appears on plan and
  schedule with matching numbers.
- [CD] Life safety plans match rated assemblies and door ratings in schedules.

## S - Structural

- [SD] Structural system and design criteria stated in the basis of design.
- [DD] Framing plans with member sizes; lateral system located and
  coordinated with architecture.
- [DD] Major equipment loads and roof equipment from other disciplines
  received and included.
- [CD] General notes state design loads and criteria from the calculations.
- [CD] Openings, sleeves and embeds coordinated with MEP and architecture.
- [CD] Connection design responsibility stated (designed or delegated).
- [CD] Foundation design consistent with the geotechnical report supplied.

## M - Mechanical / HVAC

- [SD] System concept, zoning and design conditions in the basis of design.
- [DD] Load calculations current with the architectural design.
- [DD] Equipment selected and located with service clearances.
- [DD] Main duct and pipe routes coordinated with structure and ceilings.
- [CD] Equipment schedules complete and matching plans and specs.
- [CD] Controls sequences written and coordinated with the controls section.
- [CD] Testing, adjusting, balancing and commissioning requirements
  assigned in specs.
- [CD] Electrical characteristics on schedules match electrical drawings.

## P - Plumbing

- [SD] Fixture counts and system concepts in the basis of design.
- [DD] Riser diagrams and main routes; water heater and pump selections.
- [CD] Fixture schedule matches architectural plans and specs.
- [CD] Slopes, cleanouts, venting and inverts coordinated with structure and
  civil connections.
- [CD] Utility connection points and sizes match civil drawings.

## FP - Fire protection

- [SD] Protection concept and water supply basis identified.
- [DD] Hazard classifications and system types by area for the responsible
  professional to confirm.
- [CD] Design responsibility stated (designed or delegated); performance
  criteria included if delegated.
- [CD] Riser, valve and standpipe locations coordinated with architecture.
- [CD] Sprinkler layout or criteria coordinated with ceilings and lighting.

## E - Electrical

- [SD] Service size concept and utility coordination started.
- [DD] One-line diagram; major equipment located with clearances.
- [DD] Emergency and standby power concept defined.
- [CD] Panel schedules match connected loads on all disciplines' schedules.
- [CD] Lighting fixture schedule matches reflected ceiling plans.
- [CD] Short-circuit, coordination and arc-flash study responsibility
  assigned in specs.
- [CD] Fire alarm design responsibility and interfaces stated.

## C - Civil

- [SD] Site constraints, utilities and storm water concept identified.
- [DD] Grading, utility and paving layouts coordinated with building
  footprint and finished floor elevations.
- [CD] Utility connections match MEP points of connection.
- [CD] Erosion control and site restoration requirements included.
- [CD] Accessible site routes coordinated with architecture.

## L - Landscape

- [SD] Planting and hardscape concept aligned with civil grading.
- [DD] Irrigation concept and point of connection coordinated with plumbing
  or civil.
- [CD] Planting schedule, details and specs consistent.

## T - Technology / low voltage

- [SD] Telecom room locations and pathway concept.
- [DD] Pathways, backbone and room sizes coordinated with architecture and
  electrical.
- [CD] Device plans coordinated with furniture and ceilings; security and
  access control interfaces with door hardware.

## Owner and specialty additions

Use these when the firm profile lists matching disciplines or when the user
is the owner. Cite owner documents for each item added.

Owner acceptance of a stage:
- [SD] Requirements in the owner documents the profile lists (for example,
  user requirements, basis of design, owner's project requirements) are
  traced to the design; untraced items listed.
- [SD] Stage deliverables required by the owner's capital governance gates
  (from the profile) are present.
- [DD] Changes to owner requirements are documented and approved by the
  owner, not only noted by the designer.
- [CD] Owner deliverables (acceptance tests, turnover documentation,
  training, commissioning support) required in the specs.
- [CD] Items touching quality-critical areas or systems named in the profile
  flagged for the quality reviewer.

Process equipment (where in scope):
- [DD] Equipment list with tags, utilities and connection points.
- [CD] Utility demands on equipment data sheets match utility system sizing.
- [CD] Factory and site acceptance testing responsibilities stated.

Automation and monitoring (where in scope):
- [DD] Points list and system architecture drafted.
- [CD] Sequences, alarms and setpoints coordinated with mechanical and
  process; data integrity and access requirements from owner documents
  included.

Commissioning and qualification (where in scope):
- [SD] Commissioning and qualification approach identified in owner
  documents; system boundaries started.
- [DD] System impact classification inputs available for the owner's
  quality function to decide.
- [CD] Specs require the documentation the qualification plan needs
  (for example, turnover packages, test records, calibration records).

## Checklist output rules

- One row per item with: ID, discipline, stage, check item, basis, reviewer,
  result, comment ID if raised, source.
- Basis is one of `Contract`, `Owner requirement`, `Firm standard`,
  `Prior comment theme` (each cited), or `General practice`.
- Result is `Yes`, `No`, `N/A` or `Not reviewed`. A `No` should produce a
  comment in the comment-response log.
- Add a sign-off block per discipline: reviewer role, date, and the line
  "Checklist completed - does not certify code compliance."
