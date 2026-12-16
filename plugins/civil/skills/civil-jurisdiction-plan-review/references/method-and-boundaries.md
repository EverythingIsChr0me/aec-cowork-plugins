# Jurisdiction plan review: method and professional boundaries

**Roles and industries:** Civil, site-development and roadway engineers; land-development consultants, municipal/public works and highway projects. Relevant to a pharmaceutical site expansion, but not a GMP-compliance reviewer.

**Research and value:** FHWA's milestone PS&E review process uses checklists, comment sheets and discipline responses [S01]. This supports a source-to-sheet review matrix, not a universal code checker. The inherited `civil-caltrans-plan-review` already accepts agency checklists and broad plan-review prompts, so coexistence is a real overlap to resolve.

**Build:** Require jurisdiction/agency, applicable checklist or comment letter, editions, sheet index and revisions. Output `requirement ID | agency/edition | sheet/location | source evidence | discrepancy or not assessable | draft response | reviewing role`. Use an agency-comment mode and a supplied-checklist mode. No fallback to Caltrans or invented criteria.

**Risk and decisive cases:** High if interpreted as approval. Seed an unreadable critical sheet, conflicting revisions and a valid control. Use two non-California jurisdiction packets with different supplied rules, a California non-Caltrans case and an explicit Caltrans case. Missing criteria must produce clarification or an incomplete inventory, not "compliant".

## Reference basis

References support workflow relevance, not current project law or a proven product outcome.

| ID | Source and inspection scope | Limitation |
|---|---|---|
| S01 | [FHWA Design Review Procedures](https://highways.dot.gov/federal-lands/pddm/cfl/design-review-procedures) and [linked procedure](https://highways.dot.gov/media/45456). Official indexed excerpts inspected; page fetch returned 403. | Milestone PS&E reviews, checklist/comment/response process. Not independently re-read as a full current manual. |

## Failure handling

| Condition | Required response |
|---|---|
| Missing critical source or unreadable record | Incomplete, name the gap and request a readable source. |
| Conflicting editions, periods, units or IDs | Preserve both; no silent normalization or inferred supersession. |
| Unsupported native tool or professional determination | Decline that operation and state the responsible reviewer/tool boundary. |
| External action requested | Draft only; no claimed transmission, filing, modification or approval. |
