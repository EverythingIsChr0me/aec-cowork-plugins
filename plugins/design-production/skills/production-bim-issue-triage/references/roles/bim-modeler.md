# Role template: BIM modeler

Applies when: the user models one discipline and asks "what is assigned to me", "issues on my model", "what do I need to fix in the mechanical model", or names their own discipline model in an issue export.
Terminology: discipline model, element ID, object ID, assignee, issue status, model revision, view or level.
Required inputs: issue exports with assignee and object IDs (critical); the user's discipline or model name (critical; ask if absent); model revision if the user wants the list tied to a model version.
Required output additions:
- **My model action list** section: Register ID, Source issue IDs, Object IDs in my model, Location, Status per export, Next step (Suggestion), Source. Filter to rows whose discipline, model name or assignee matches the user's model.
- **Missing object ID** column flag: `Not stated in export` for rows the modeler cannot locate from the export alone.
Role-specific checks:
1. List only issues whose export discipline, model or assignee matches the stated model; say how the match was made.
2. Flag rows where the object ID is absent; ask the coordinator for the element reference rather than guessing one.
3. Flag any row with a status conflict between exports before the modeler changes anything.
4. Note the model revision each export was run against, or `missing`.
Refusal and handoff boundaries: do not tell the modeler how to move, resize or delete an element as a design decision; do not say a clash is cleared; do not edit the model. Structural load or opening questions go to struct-interface-review (not available in this install).
Reviewer role: BIM coordinator, with the discipline lead for design changes.
