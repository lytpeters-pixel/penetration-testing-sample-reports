# Sample penetration test report · HTTP response hardening

**Assessment date** December 9, 2026

**Engagement type** Controlled local training lab

**Portfolio** Peter Olaitan · AI-assisted assessment and documentation

## Executive summary

The baseline HTML fixture lacked a framing policy and several browser hardening headers. The hardened fixture returned an enforcing Content Security Policy with a restrictive framing directive, set a restrictive referrer policy, and disabled MIME sniffing. These changes demonstrate a viable configuration pattern for the fixture. Confirm route coverage and browser behavior before applying the same policy to a deployed application.

## Scope and methodology

The scope included `/baseline` and `/hardened` in the bundled IPv4 loopback lab and their single-response synthetic captures. The analyzer preserved duplicate headers, evaluated a fixed browser baseline and generated JSON. The lab exercised ordinary GET responses and checked redirect behavior separately.

- [Baseline capture analysis](../evidence/baseline.json)
- [Hardened capture analysis](../evidence/hardened.json)

## Findings

| ID | Title | Rating | Validation status |
| --- | --- | --- | --- |
| WEB-01 | Framing controls absent on baseline HTML | Low | Configuration observed. Alternate hardened fixture checked. |
| WEB-02 | MIME-sniffing protection absent on baseline HTML | Informational | Configuration observed. Alternate hardened fixture checked. |

### WEB-01 · Framing controls absent on baseline HTML

**Observed evidence** The baseline result for Framing policy was `missing`. The baseline provided neither an enforced CSP framing directive nor a recognized X-Frame-Options value.

**Impact and rating** Framing may be possible where the browser and delivery stack allow it. A production page with sensitive user actions could warrant a higher rating after impact is confirmed. The lab displays static content, so the rating reflects a configuration weakness with limited demonstrated impact.

**Remediation** Apply `Content-Security-Policy: frame-ancestors 'none'` to HTML pages that require no embedding. Use a narrowly approved embedding policy when legitimate integration requires it.

**Validation** The hardened fixture returned a restrictive framing directive and the analyzer recorded `pass`. Verify the original route after deployment and check intended embedding behavior in supported browsers.

### WEB-02 · MIME-sniffing protection absent on baseline HTML

**Observed evidence** The baseline result for X-Content-Type-Options was `missing`.

**Impact and rating** A missing directive removes one layer of browser hardening. Practical impact depends on content types, resource usage and whether the application hosts user-controlled content.

**Remediation** Return accurate Content-Type values and set `X-Content-Type-Options: nosniff` on relevant responses.

**Validation** The hardened fixture returned `nosniff` and the analyzer recorded `pass`. Test resource and error responses as well as ordinary HTML.

## Validation plan

| Priority | Owner | Acceptance evidence |
| --- | --- | --- |
| 1 | Web delivery owner | Sample the affected HTML route after the change. Confirm the approved framing policy and legitimate embedding in a supported browser. |
| 2 | Application owner | Sample document, script and error responses. Verify accurate Content-Type and nosniff. |

The hardened fixture comparison was completed. Validation against a changed deployment remains pending.

## Limitations

The lab did not exercise browser framing, user interaction, authenticated functions, TLS or externally hosted content. Other baseline header omissions are configuration review items here. The two routes are fixtures for different configurations, so the observed contrast demonstrates the proposed configuration and does not establish a production retest.
