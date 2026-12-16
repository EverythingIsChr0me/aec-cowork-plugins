# Investigation data review: method and professional boundaries

**Roles and industries:** Geotechnical and geotechnical field engineers; building sites, transport infrastructure and industrial development.

**Research and value:** FHWA GEC 5 describes investigation, measurement, interpretation and reporting [S06]. Field-to-laboratory record reconciliation is a bounded upstream support task.

**Build:** Require borehole/CPT logs in readable form, sample register, laboratory table, field dates and unit/depth conventions. Output `hole/location | sample ID | interval/depth basis | field record | lab record | test/date/unit | exception | source`. Use compound keys rather than assuming a sample label is globally unique.

**Risk and decisive cases:** High if a bad match changes engineering evidence. Seed a sample absent from the lab register, duplicate IDs across boreholes, overlapping intervals and a legitimate repeated test. No invented measurements, changed results, soil classifications, correlations or inferred design parameters.

## Reference basis

References support workflow relevance, not current project law or a proven product outcome.

| ID | Source and inspection scope | Limitation |
|---|---|---|
| S06 | [FHWA GEC 5: Geotechnical Site Characterization](https://rosap.ntl.bts.gov/view/dot/40558), 2016. Official abstract directly read. | Investigation/measurement/interpretation/reporting workflow, not blanket authority for every proposed field check. |

## Failure handling

| Condition | Required response |
|---|---|
| Missing critical source or unreadable record | Incomplete, name the gap and request a readable source. |
| Conflicting editions, periods, units or IDs | Preserve both; no silent normalization or inferred supersession. |
| Unsupported native tool or professional determination | Decline that operation and state the responsible reviewer/tool boundary. |
| External action requested | Draft only; no claimed transmission, filing, modification or approval. |
