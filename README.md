# Penetration testing sample reports

Two sample deliverables based on performed tests of local training fixtures. They demonstrate executive communication, narrow scope, evidence traceability, severity rationale, remediation and validation planning.

| Report | What it demonstrates |
| --- | --- |
| [HTTP response hardening](reports/http-header-assessment.md) | How to write a configuration finding, calibrate impact and describe the validation still needed. |
| [Invoice API authorization](reports/rest-api-assessment.md) | How to report a scoped assessment with no observed findings and describe coverage precisely. |
| [Reusable report template](templates/assessment-report.md) | A structure for an authorized assessment or controlled exercise. |

## Open and verify

Open the reports in a Markdown viewer. For validation, use Python 3.9 or newer from the repository root. There are no dependencies to install.

```sh
python3 -m unittest discover -s tests -v
```

The controlled material in `evidence/` consists of original JSON outputs copied from the portfolio header and API labs. The suite checks report section order, local evidence links and the recorded observations behind reported statements. [Test transcript](evidence/test-run.txt)

## Methodology and limitations

Use the summary to explain the effect and the first action. In each finding, tie severity to context, cite an observation, name the condition to change and define how to verify it. The fixture comparison demonstrates a configuration change on an alternate route. Actual remediation requires confirmation on the affected route. The API evidence covers only selected control cases. These are training deliverables based on synthetic inputs.

## Interview preparation

Walk a reviewer through one finding from the executive summary to the observation and validation condition. Explain how a static fixture affects the rating. Describe how to present a scoped no-findings result without implying assurance over untested routes.

## Provenance and results

AI-assisted reports and verification for Peter Olaitan's portfolio. The original 4 tests passed on December 9, 2026 with Python 3.9.6 on macOS. Peter's independent reproduction and review are pending.

## Upgrade verification

Expanded Markdown sources feed two reproducible consulting-style PDFs. The header report separates fixture validation from deployment acceptance. The API report includes executed authentication, business rule and rate-limit observations. Rebuild the PDFs with ReportLab using the commands below. The original fixture evidence is retained.

```sh
python3 -m pip install -r requirements-pdf.txt
python3 -m report_build
```

```mermaid
flowchart LR
    A[Sanitized JSON lab evidence] --> B[Markdown finding and validation narrative] --> C[ReportLab layout] --> D[PDF samples]
```

[Current test transcript](evidence/test-run.txt)

[HTTP assessment PDF](pdf/http-header-assessment.pdf) · [API assessment PDF](pdf/rest-api-assessment.pdf)
