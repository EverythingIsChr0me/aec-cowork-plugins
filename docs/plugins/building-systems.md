# Building Systems for Cowork

For mechanical, electrical, plumbing, fire protection and commissioning engineers. It drafts the traceability and evidence checks that keep MEP design and commissioning honest.

> [!NOTE]
> Building Systems was packaged with the other plugins but has not yet been assigned to users in the demo tenant, so there's no screenshot on this page. See [Status](../status.md).

## Skills

| Skill | Use it to | Try saying |
| --- | --- | --- |
| Design coordination review (`mep-design-coordination-review`) | Trace the Owner's Project Requirements to the Basis of Design and each discipline's narrative, and list conflicts and open questions. | *Trace the OPR to the BOD and the MEP narratives.* |
| Equipment tag check (`mep-equipment-tag-check`) | Reconcile equipment schedule revisions, specs and selections into one tag consistency table. | *Compare Rev B and Rev C of the equipment schedule against the spec.* |
| Commissioning evidence (`mep-commissioning-evidence`) | Build a commissioning evidence matrix, open deficiency log and systems-manual index. | *Which functional tests have no recorded result?* |

In these skills, "equipment schedule" means the equipment table on the drawings, not a timeline.

Full prompts are in the [prompt library](../prompts.md#building-systems).

## See it work

The [equipment tag check example](../../examples/equipment-tag-check/README.md) has a two-revision equipment schedule, spec excerpts and selection data with planted mismatches.

## What it won't do

- Size systems or select equipment.
- Run tests, witness tests or sign acceptance.
- Mark a test complete without a recorded result.

## Sample files

[`tests/fixtures`](../../tests/fixtures) has a synthetic input set for each skill, under the skill's name.
