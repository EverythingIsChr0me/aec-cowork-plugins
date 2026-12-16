# Screening question categories

The categories below say WHAT to screen. They do not supply answers.
Every trigger, threshold, fee and timeline must be read from a cited,
current source for the specific jurisdiction (see
`references/source-rules-and-proposal-summary.md`). If no source answers
a question, the result is `Not found - verify with AHJ`.

Use the IDs as the category column in the screening results table.
Inputs refer to `ahj_screening.inputs` in the firm profile.

## Core categories (screen every time)

### C01 Zoning and use permit pathway
- Questions: What is the zoning and General Plan designation? Is the
  proposed use permitted by right, conditionally permitted (use permit or
  similar) or not permitted? Is a rezone, General Plan amendment,
  specific plan or development agreement likely?
- Driving inputs: project type, existing and proposed building SF.
- Where to look: zoning code use tables, zoning map or parcel viewer,
  specific plans covering the site.
- Do not assert: a zoning designation from memory or from a neighboring
  parcel.

### C02 Design review and site plan review
- Questions: Is design review, site plan review or architectural review
  required, and at staff, commission or council level? What submittal
  checklist applies?
- Driving inputs: project type, proposed SF, new construction or
  addition.
- Where to look: zoning code procedures chapter, planning department
  application checklists.

### C03 Environmental review level (CEQA)
- Questions: Is the agency likely to treat the project as exempt, or to
  require an initial study leading to a negative declaration, mitigated
  negative declaration or EIR? Is there a prior EIR (General Plan or
  specific plan) the project may tier from? Which technical studies does
  the agency usually ask for (traffic, air quality, noise, biology,
  cultural, geotechnical)?
- Driving inputs: project type, site acreage, proposed SF, existing use.
- Where to look: agency CEQA guidelines or thresholds documents, recent
  environmental documents for similar projects on the agency site.
- Do not assert: that a project qualifies for a particular exemption.
  The lead agency decides; write "possible exemption to discuss".

### C04 Grading permit triggers
- Questions: When is a grading permit required (by volume, area, cut or
  fill height, or location)? Are there seasonal grading limits, haul
  route approvals or geotechnical report requirements?
- Driving inputs: disturbed acreage, site acreage.
- Where to look: grading ordinance, public works or building department
  grading checklist.

### C05 State construction stormwater permit (CGP)
- Questions: Does the project need coverage under the statewide
  Construction General Permit, and what does that mean for SWPPP and
  schedule?
- Driving inputs: disturbed acreage, and whether the site is part of a
  larger common plan of development.
- Where to look: the State Water Resources Control Board's current CGP
  order and fact sheet.
- Note: coverage is commonly triggered by one acre or more of land
  disturbance, or less when the site is part of a larger common plan of
  development. Confirm the trigger in the current permit order and cite
  it with its adoption date.

### C06 Local MS4 and LID post-construction requirements
- Questions: Which municipal stormwater permit covers the jurisdiction?
  What amount of new or replaced impervious area triggers site design,
  source control, treatment (LID) or hydromodification requirements?
  Is a stormwater control plan or O&M agreement required?
- Driving inputs: new or replaced impervious SF, project type, site
  acreage.
- Where to look: the agency's stormwater or LID manual, the countywide
  stormwater program guidance, the Regional Water Quality Control Board
  permit for the area.
- Do not assert: any impervious area threshold that is not in a cited
  current document. Thresholds differ by permit and change on reissue.

### C07 Traffic study and transportation review
- Questions: When does the agency require a traffic impact study or a
  vehicle miles traveled (VMT) analysis? What screening criteria does the
  agency publish? Are frontage improvements or signal modifications
  typically conditioned?
- Driving inputs: project type, proposed SF.
- Where to look: agency transportation impact study guidelines and VMT
  guidelines.

### C08 Caltrans encroachment and state highway frontage
- Questions: Does any work (driveway, utility connection, drainage
  outfall, frontage improvement, traffic control) fall in the state
  highway right of way? Which Caltrans district? Is Caltrans review of
  the local environmental document or traffic study likely?
- Driving inputs: frontage on a state highway (Y/N).
- Where to look: Caltrans Encroachment Permits Manual (current edition),
  the district's encroachment permit office pages.
- Note: work within the state highway right of way generally needs a
  Caltrans encroachment permit. State timing only from the cited
  Caltrans source.

### C09 Fire access and water supply
- Questions: What fire apparatus access, turning and hydrant spacing
  standards apply? Which fire agency reviews (city, county or district)?
  Is a fire flow test or fire flow letter required?
- Driving inputs: proposed SF, project type.
- Where to look: local fire code amendments, fire department plan review
  standards.

### C10 Utility will-serve and capacity
- Questions: Who provides water, sewer, storm drainage and dry
  utilities? Are will-serve or capacity letters required at application?
  Are there known capacity or moratorium issues published by the
  provider?
- Driving inputs: proposed SF, project type, site location.
- Where to look: water and sewer district or city utility pages,
  master plans, published will-serve procedures.

### C11 Fees and impact fees
- Questions: Which fee categories are likely (planning application,
  plan check and inspection, development impact fees, utility connection
  fees, school fees, regional transportation fees)? Is there a current
  fee schedule, and when was it adopted?
- Where to look: the agency's current fee schedule or master fee
  resolution, district fee schedules.
- Do not assert: any fee amount without the schedule's effective date
  and URL. Prefer listing fee categories to confirm over estimating.

### C12 Typical review timelines
- Questions: What review durations does the agency publish for each
  application type? How often do planning commissions or design review
  boards meet? What are the hearing notice lead times?
- Where to look: agency processing time targets, commission calendars.
- Do not assert: an unpublished duration. Firm experience may be shown
  as `Firm knowledge - not code`.

## Conditional categories (screen when the inputs or sources suggest)

| ID | Category | Screen when |
| --- | --- | --- |
| C13 | Floodplain and drainage master plan | Site near a mapped flood zone, levee or creek |
| C14 | Biological, habitat conservation plan or wetlands | Undeveloped site, creek, vernal pools, HCP area |
| C15 | Cultural and tribal consultation | Undeveloped site or CEQA review likely |
| C16 | Land division or lot merger (map) | More than one parcel or a new parcel is needed |
| C17 | Annexation or boundary change | Site outside city limits but within a sphere of influence |
| C18 | Airport land use compatibility | Site within an airport influence area |
| C19 | Hazardous materials and operations permits | Industrial, manufacturing or fuel storage uses |
| C20 | Building and accessibility plan check sequencing | Always for vertical projects; note only the review path |

In owner profiles, route C19 and any operations permit to the function
named in `ahj_screening.owner_flags`, and route any schedule risk to a
funding or validation gate to the named owner.
