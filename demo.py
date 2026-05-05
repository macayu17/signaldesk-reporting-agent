from pathlib import Path

from report_agent.agent import run_reporting_agent


if __name__ == "__main__":
    root = Path(__file__).parent
    bundle = run_reporting_agent(
        input_dir=root / "data" / "sample",
        output_dir=root / "outputs",
        client="Acme SaaS",
        week_ending="2026-05-04",
    )
    print(f"Generated {len(bundle.findings)} metric checks for {bundle.client}.")
    print(f"Open: {bundle.output_dir / (bundle.client_slug + '-weekly-report.md')}")
