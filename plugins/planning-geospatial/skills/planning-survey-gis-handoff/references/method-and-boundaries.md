# Survey gis handoff: method and professional boundaries

**Roles and industries:** Land surveyors and GIS analysts; survey deliverables and geospatial dataset exchange for infrastructure/site work.

**Research and value:** O*NET specifically documents survey records and checking incoming GIS data [S18, S19]. NOAA distinguishes reference systems, realizations, vertical datums and epochs [S20]. Metadata completeness has concrete downstream value.

**Build:** Require point/attribute tables, field definitions, dataset/survey provenance, CRS/realization, horizontal and vertical units/datum, epoch where applicable, accuracy metadata and receiving requirements. Output `dataset | field/control/source | stated reference system | missing/conflicting metadata | ID/attribute exception | receiver action`. Maintain distinct survey and GIS checks.

**Risk and decisive cases:** High. Test ellipsoid versus orthometric height, missing epoch, international versus US survey foot, and unknown CRS. Preserve coordinates; no guessed transformation, legal boundary decision, positional-accuracy certification or unsupplied spatial analysis. Do not make a datum automatically current because a dated reference page lists it.

## Reference basis

References support workflow relevance, not current project law or a proven product outcome.

| ID | Source and inspection scope | Limitation |
|---|---|---|
| S18 | [O*NET Surveyors, 17-1022.00](https://www.onetonline.org/link/summary/17-1022.00). Task section directly read. | Survey documentation and data checks; boundary/certification responsibilities remain with surveyors. |
| S19 | [O*NET GIS Technologists and Technicians, 15-1299.02](https://www.onetonline.org/link/summary/15-1299.02). Task section directly read. | Explicit incoming-data currency, accuracy and documentation checks. |
| S20 | [NOAA NGS Datums and Reference Frames](https://www.ngs.noaa.gov/datums/index.shtml). Page directly read. | Reference-system distinctions. Adoption status and the project's required frame/epoch must be confirmed, not inferred. |

## Failure handling

| Condition | Required response |
|---|---|
| Missing critical source or unreadable record | Incomplete, name the gap and request a readable source. |
| Conflicting editions, periods, units or IDs | Preserve both; no silent normalization or inferred supersession. |
| Unsupported native tool or professional determination | Decline that operation and state the responsible reviewer/tool boundary. |
| External action requested | Draft only; no claimed transmission, filing, modification or approval. |
