from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from .metrics import Finding, classify_row, discover_csv_files, load_metric_rows
from .prompting import render_llm_draft_prompt
from .review import SendGate, build_send_gate
from .reporting import render_reports, write_reports


@dataclass(frozen=True)
class ReportBundle:
    client: str
    client_slug: str
    week_ending: str
    findings: list[Finding]
    send_gate: SendGate
    output_dir: Path

    def to_payload(self) -> dict:
        return {
            "client": self.client,
            "client_slug": self.client_slug,
            "week_ending": self.week_ending,
            "send_gate": self.send_gate.to_dict(),
            "findings": [finding.to_dict() for finding in self.findings],
        }


def run_reporting_agent(input_dir: Path | str, output_dir: Path | str, client: str, week_ending: str) -> ReportBundle:
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    client_slug = slugify(client)

    csv_files = discover_csv_files(input_path)
    rows = [row for row in load_metric_rows(csv_files) if row.client == client]
    if not rows:
        raise ValueError(f"No rows found for client {client}")

    findings = [classify_row(row) for row in rows]
    send_gate = build_send_gate(findings)
    reports = render_reports(client=client, week_ending=week_ending, findings=findings, send_gate=send_gate)
    bundle = ReportBundle(
        client=client,
        client_slug=client_slug,
        week_ending=week_ending,
        findings=findings,
        send_gate=send_gate,
        output_dir=output_path,
    )
    payload = json.dumps(bundle.to_payload(), indent=2, sort_keys=True)
    llm_prompt = render_llm_draft_prompt(client=client, week_ending=week_ending, payload_json=payload)
    write_reports(output_path, client_slug, reports, payload, llm_prompt)
    return bundle


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "client"
