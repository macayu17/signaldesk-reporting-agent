from __future__ import annotations

import argparse
from pathlib import Path

from .agent import run_reporting_agent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a client weekly report from marketing CSV exports.")
    parser.add_argument("--input", required=True, type=Path, help="Directory containing CSV exports")
    parser.add_argument("--out", required=True, type=Path, help="Directory for generated reports")
    parser.add_argument("--client", required=True, help="Client name to process")
    parser.add_argument("--week", required=True, help="Week ending date, for example 2026-05-04")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    bundle = run_reporting_agent(
        input_dir=args.input,
        output_dir=args.out,
        client=args.client,
        week_ending=args.week,
    )
    print(f"Generated report package for {bundle.client} in {bundle.output_dir}")
    print(f"Metrics analyzed: {len(bundle.findings)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
