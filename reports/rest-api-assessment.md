# Sample penetration test report · Invoice API authorization

**Assessment date** December 9, 2026

**Engagement type** Controlled in-process training lab

**Portfolio** Peter Olaitan · AI-assisted assessment and documentation

## Executive summary

The selected controls produced the expected results in eight synthetic API scenarios. Ownership rules separated invoice access between the two members. The reconciliation function was available to the auditor with aggregate output. The evidence supports those application decisions for the fixed lab cases.

## Scope and methodology

Scope included reads for the invoice collection, invoice detail and reconciliation, using two member identities, one auditor and an absent identity. The WSGI harness provided identity internally. The assessment compared expected and observed response statuses and separately asserted data projection, response headers and denial behavior.

- [Captured WSGI responses](../evidence/api-observations.json)

## Findings

No findings were observed within the assessed cases.

| Control | Observed evidence |
| --- | --- |
| Identity required | Unassigned identity received 401. |
| Record ownership | The owner received 200. A different member and an absent record received 404 with matching error bodies. |
| Function access | The member received 403. The auditor received an aggregate with 200. |
| Request bounds | A page limit of one returned one item. A limit of six received 400. |
| Response minimization | Owner detail exposed the invoice ID and amount only. Captured responses used `Cache-Control: no-store`. |

## Limitations

Only the modeled decisions are covered. Credential issuance, transport, timing behavior, concurrency, real datastore limits and write operations were outside scope. A deployment retest should verify the identity boundary, tenant restrictions in data queries, and cache behavior at each delivery layer using authorized test accounts.
