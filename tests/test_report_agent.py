import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from report_agent.agent import run_reporting_agent
from report_agent.metrics import classify_metric_change, load_metric_rows


class MetricLoadingTests(unittest.TestCase):
    def test_load_metric_rows_rejects_missing_required_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "broken.csv"
            path.write_text("client,source,metric,current_week\nAcme,GA4,Sessions,100\n", encoding="utf-8")

            with self.assertRaises(ValueError) as error:
                load_metric_rows([path])

            self.assertIn("previous_week", str(error.exception))

    def test_classify_metric_change_handles_zero_baseline_as_context_not_fake_growth(self):
        result = classify_metric_change(
            metric="Conversions",
            unit="count",
            previous=0,
            current=12,
            good_direction="up",
            warn_threshold=0.10,
            critical_threshold=0.25,
        )

        self.assertEqual(result.percent_delta, None)
        self.assertEqual(result.severity, "watch")
        self.assertIn("no prior-week baseline", result.reason)

    def test_classify_metric_change_flags_bad_drop_for_upward_metric(self):
        result = classify_metric_change(
            metric="Organic Clicks",
            unit="count",
            previous=1200,
            current=810,
            good_direction="up",
            warn_threshold=0.10,
            critical_threshold=0.25,
        )

        self.assertAlmostEqual(result.percent_delta, -0.325)
        self.assertEqual(result.severity, "critical")
        self.assertEqual(result.direction, "down")


class ReportingAgentTests(unittest.TestCase):
    def test_reporting_agent_creates_client_and_internal_outputs_from_csv_exports(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "data"
            out_dir = root / "outputs"
            data_dir.mkdir()
            rows = [
                ["client", "source", "channel", "metric", "unit", "previous_week", "current_week", "good_direction", "warn_threshold", "critical_threshold", "note"],
                ["Acme SaaS", "GA4", "Website", "Sessions", "count", "10000", "11800", "up", "0.10", "0.25", "Landing page refresh went live"],
                ["Acme SaaS", "Google Search Console", "SEO", "Organic Clicks", "count", "1200", "810", "up", "0.10", "0.25", "Two high-value pages lost rankings"],
                ["Acme SaaS", "Google Ads", "Paid Search", "Cost per Lead", "currency", "92", "74", "down", "0.10", "0.25", "Lead quality unchanged in CRM spot check"],
                ["Acme SaaS", "Google Ads", "Paid Search", "Conversions", "count", "0", "12", "up", "0.10", "0.25", "New campaign launched with no prior baseline"],
            ]
            with (data_dir / "weekly_metrics.csv").open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerows(rows)

            bundle = run_reporting_agent(
                input_dir=data_dir,
                output_dir=out_dir,
                client="Acme SaaS",
                week_ending="2026-05-04",
            )

            client_report = out_dir / "acme-saas-weekly-report.md"
            internal_review = out_dir / "acme-saas-internal-review.md"
            payload = out_dir / "acme-saas-report-payload.json"
            llm_prompt = out_dir / "acme-saas-llm-draft-prompt.md"

            self.assertTrue(client_report.exists())
            self.assertTrue(internal_review.exists())
            self.assertTrue(payload.exists())
            self.assertTrue(llm_prompt.exists())
            self.assertIn("Organic Clicks fell 32.5%", client_report.read_text(encoding="utf-8"))
            self.assertIn("1 metric has weak or missing baselines", client_report.read_text(encoding="utf-8"))
            self.assertIn("Send Gate: Blocked", client_report.read_text(encoding="utf-8"))
            self.assertIn("Human review required", internal_review.read_text(encoding="utf-8"))
            self.assertIn("Owner Queue", internal_review.read_text(encoding="utf-8"))
            self.assertIn("SEO owner", internal_review.read_text(encoding="utf-8"))
            self.assertIn("Estimated manual time saved", internal_review.read_text(encoding="utf-8"))
            self.assertIn("no prior-week baseline", internal_review.read_text(encoding="utf-8"))
            self.assertIn("Do not invent metrics", llm_prompt.read_text(encoding="utf-8"))
            saved = json.loads(payload.read_text(encoding="utf-8"))
            self.assertEqual(saved["client"], "Acme SaaS")
            self.assertEqual(saved["send_gate"]["status"], "blocked")
            self.assertIn("SEO owner", saved["send_gate"]["owners"])
            self.assertGreaterEqual(len(saved["findings"]), 4)
            self.assertEqual(bundle.client_slug, "acme-saas")


if __name__ == "__main__":
    unittest.main()
