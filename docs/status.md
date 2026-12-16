# Status

**Pilot, with prototypes.** Last updated 2026-12-11.

## Plugins

| Plugin | Version | Skills | Status |
| --- | --- | --- | --- |
| Project Delivery for Cowork | 0.1.0 | 6 | Pilot |
| Construction Ops for Cowork | 0.1.0 | 9 | Pilot |
| Design Production for Cowork | 0.1.0 | 4 | Pilot |
| Building Systems for Cowork | 0.1.0 | 3 | Pilot |
| Civil Engineering for Cowork | 1.0.2 | 7 + 3 prototypes | The 7 were released earlier and carried forward; [3 prototypes](plugins/prototypes.md#civil-engineering-3-more-skills) added |
| Structural for Cowork | 0.1.0 | 2 | [Prototype](plugins/prototypes.md#structural-for-cowork) |
| Geotechnical for Cowork | 0.1.0 | 3 | [Prototype](plugins/prototypes.md#geotechnical-for-cowork) |
| Environmental for Cowork | 0.1.0 | 4 | [Prototype](plugins/prototypes.md#environmental-for-cowork) |
| Architecture for Cowork | 0.1.0 | 2 | [Prototype](plugins/prototypes.md#architecture-for-cowork) |
| Planning & GIS for Cowork | 0.1.0 | 3 | [Prototype](plugins/prototypes.md#planning--gis-for-cowork) |

That makes 46 skills: 29 pilot and Civil skills and 17 prototypes. Two more candidates are held out of every build until a comparative evaluation shows they add value.

## What has been tested

| Check | Result |
| --- | --- |
| Build and package validation for all ten plugins (`--scope full`) | Passes |
| Unit tests for the build and evaluation tools | Pass, and run on every pull request |
| Each pilot skill has a synthetic input set and a gold file of expected findings | Done for all 22 |
| Each prototype has synthetic valid, incomplete, refusal and role cases | Done for all 17 |
| Uploaded and assigned in a demo tenant | The four pilot plugins and Civil were uploaded. Building Systems isn't assigned to users yet. Prototypes haven't been uploaded. |
| Live runs in Cowork | Meeting minutes and estimate review produced the expected findings ([examples](../examples/README.md)). Other pilot skills have had spot checks only. Prototypes: not run. |
| Repeated, graded live evaluation of all skills | Not yet run |
| Review of outputs by working practitioners | Not yet run |

## Why several plugins instead of one

The pilot skills started as one large package. Testing found that Cowork picked the right skill less reliably as the number of similar skills grew, so the skills were split by the team that uses them. Splitting them also lets admins give each team only the plugins it needs.

All ten plugins have not yet been tested switched on together. An early routing test with ten plugins picked the right skill 81% of the time, below the target. Switch on only the plugins each team needs.

## What's next

1. Run repeated, graded evaluations of every pilot skill in Cowork.
2. Run the prototypes live and have practitioners review the results. Promote the ones that prove useful.
3. Retest skill selection with all ten plugins switched on.
4. Retire the older AEC for Cowork plugin so that each skill exists only once.

## Feedback

Tell us which prompts worked, which didn't and which tasks you'd like covered. See [Feedback](../README.md#feedback).
