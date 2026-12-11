import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ["Executive summary", "Scope and methodology", "Findings", "Validation plan", "Limitations"]


class ReportTests(unittest.TestCase):
    def load_evidence(self, name):
        return json.loads((ROOT / "evidence" / name).read_text(encoding="utf-8"))

    def test_reports_and_template_have_sections_in_order(self):
        paths = sorted((ROOT / "reports").glob("*.md")) + [ROOT / "templates/assessment-report.md"]
        self.assertEqual(len(paths), 3)
        for path in paths:
            self.assertEqual(re.findall(r"^## (.+)$", path.read_text(), re.MULTILINE), SECTIONS)

    def test_report_evidence_links_are_local_and_resolve(self):
        for path in (ROOT / "reports").glob("*.md"):
            links = re.findall(r"\]\(([^)]+)\)", path.read_text())
            self.assertTrue(links)
            for link in links:
                target = (path.parent / link).resolve()
                self.assertEqual(target.parent, ROOT / "evidence")
                self.assertTrue(target.is_file())

    def test_header_findings_and_hardening_match_evidence(self):
        for name in ["Framing policy", "X-Content-Type-Options"]:
            for filename, expected in [("baseline.json", "missing"), ("hardened.json", "pass")]:
                status = {check["name"]: check["status"] for check in self.load_evidence(filename)["checks"]}
                self.assertEqual(status[name], expected)

    def test_api_statement_matches_observed_cases(self):
        cases = {case["case"]: case["observed"] for case in self.load_evidence("api-observations.json")}
        statuses = {
            "missing_identity": 401, "owner_reads_record": 200, "other_member_denied": 404,
            "missing_record": 404, "member_denied_reconciliation": 403, "auditor_reads_summary": 200,
            "valid_page_limit": 200, "out_of_range_page_limit": 400,
        }
        self.assertEqual({name: case["status"] for name, case in cases.items()}, statuses)
        self.assertEqual(cases["other_member_denied"]["body"], cases["missing_record"]["body"])
        self.assertEqual(set(cases["owner_reads_record"]["body"]), {"id", "amount_cents"})
        self.assertEqual(len(cases["valid_page_limit"]["body"]["items"]), 1)
        self.assertTrue(all(case["headers"]["cache-control"] == "no-store" for case in cases.values()))

    def test_control_extension_statements_match_observations(self):
        cases = {row["case"]: row["observed"] for row in self.load_evidence("api-control-results.json")}
        for name, status in {"credential_required": 401, "revoked_credential": 401,
                             "principal_budget": 429, "window_boundary": 200,
                             "owner_preview": 200, "authoritative_balance": 409,
                             "invalid_amount": 400, "separate_principal_and_ownership": 404}.items():
            self.assertEqual(cases[name]["status"], status)
        self.assertEqual(cases["owner_preview"]["body"]["mode"], "preview")
        self.assertIn("retry-after", cases["principal_budget"]["headers"])
