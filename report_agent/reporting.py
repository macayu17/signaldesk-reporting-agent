from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .metrics import Finding, format_number
from .review import SendGate


@dataclass(frozen=True)
class RenderedReports:
    client_report: str
    internal_review: str


def render_reports(client: str, week_ending: str, findings: list[Finding], send_gate: SendGate) -> RenderedReports:
    ordered = sorted(findings, key=_finding_sort_key)
    client_report = "\n".join(_client_report_lines(client, week_ending, ordered, send_gate)).strip() + "\n"
    internal_review = "\n".join(_internal_review_lines(client, week_ending, ordered, send_gate)).strip() + "\n"
    return RenderedReports(client_report=client_report, internal_review=internal_review)


def write_reports(output_dir: Path, client_slug: str, reports: RenderedReports, payload: str, llm_prompt: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / f"{client_slug}-weekly-report.md").write_text(reports.client_report, encoding="utf-8")
    (output_dir / f"{client_slug}-internal-review.md").write_text(reports.internal_review, encoding="utf-8")
    (output_dir / f"{client_slug}-report-payload.json").write_text(payload, encoding="utf-8")
    (output_dir / f"{client_slug}-llm-draft-prompt.md").write_text(llm_prompt, encoding="utf-8")


def _client_report_lines(client: str, week_ending: str, findings: list[Finding], send_gate: SendGate) -> list[str]:
    wins = [item for item in findings if item.change.severity == "win"]
    risks = [item for item in findings if item.change.severity in {"critical", "warning"}]
    watches = [item for item in findings if item.change.severity == "watch"]

    lines = [
        f"# Weekly Performance Report: {client}",
        "",
        f"Week ending: {week_ending}",
        "",
        "## Read This First",
        _summary_sentence(wins, risks, watches),
        "",
        f"Send Gate: {send_gate.label}. {send_gate.reason}",
        "",
        "## What Changed",
    ]

    for finding in findings:
        lines.append(f"- {_client_metric_sentence(finding)}")

    lines.extend([
        "",
        "## Recommended Next Moves",
    ])
    lines.extend(_next_moves(risks, watches))

    lines.extend([
        "",
        "## Human Approval Notes",
        "This report was drafted by an agent, but it should not be sent blindly. A human should approve any metric tagged as a risk, any zero-baseline result, and any recommendation that changes budget or strategy.",
    ])
    return lines


def _internal_review_lines(client: str, week_ending: str, findings: list[Finding], send_gate: SendGate) -> list[str]:
    lines = [
        f"# Internal Review Notes: {client}",
        "",
        f"Week ending: {week_ending}",
        "",
        "## Send Gate",
        f"- Status: {send_gate.label}",
        f"- Reason: {send_gate.reason}",
        f"- Estimated manual time saved: {send_gate.estimated_manual_minutes_saved} minutes",
        "",
        "## Owner Queue",
    ]

    if send_gate.owners:
        for owner in send_gate.owners:
            lines.append(f"- {owner}")
    else:
        lines.append("- Account owner")

    lines.extend([
        "",
        "## Human review required",
    ])

    review_items = [item for item in findings if item.change.severity in {"critical", "warning", "watch"}]
    if not review_items:
        lines.append("- No required escalations. Spot-check tracking before sending as usual.")
    else:
        for item in review_items:
            lines.append(f"- {item.row.source} / {item.row.metric}: {item.change.reason}. {item.reviewer_note}")
            if item.row.note:
                lines.append(f"  Context from export: {item.row.note}")

    lines.extend([
        "",
        "## All Metric Checks",
    ])
    for item in findings:
        lines.append(f"- [{item.change.severity}] {_client_metric_sentence(item)}")

    lines.extend([
        "",
        "## Production Notes",
        "- Replace CSV files with GA4, Search Console, Google Ads, and CRM API pulls.",
        "- Keep deterministic validation before the LLM step so bad data is caught before narrative generation.",
        "- Use the LLM only for wording and synthesis. Do not let it invent numbers or change metric classifications.",
    ])
    return lines


def _summary_sentence(wins: list[Finding], risks: list[Finding], watches: list[Finding]) -> str:
    parts: list[str] = []
    if wins:
        parts.append(_metric_phrase(len(wins), "improved enough to call out"))
    if risks:
        parts.append(_metric_phrase(len(risks), "needs account-team context", "need account-team context"))
    if watches:
        parts.append(_metric_phrase(len(watches), "has weak or missing baselines", "have weak or missing baselines"))
    if not parts:
        return "Performance stayed inside the normal weekly band. The account team should still spot-check tracking before sending."
    return "This week, " + ", ".join(parts) + "."


def _metric_phrase(count: int, singular_tail: str, plural_tail: str | None = None) -> str:
    if count == 1:
        return f"1 metric {singular_tail}"
    return f"{count} metrics {plural_tail or singular_tail}"


def _client_metric_sentence(finding: Finding) -> str:
    row = finding.row
    change = finding.change
    previous = format_number(change.previous, change.unit)
    current = format_number(change.current, change.unit)

    if change.percent_delta is None:
        return f"{row.source} {row.metric} moved from {previous} to {current}. The agent did not calculate growth because there is no prior-week baseline."

    verb = "rose" if change.direction == "up" else "fell" if change.direction == "down" else "held flat"
    percent = abs(change.percent_delta)
    context = f" {row.note}" if row.note else ""
    return f"{row.source} {row.metric} {verb} {percent:.1%}, from {previous} to {current}.{context}"


def _next_moves(risks: list[Finding], watches: list[Finding]) -> list[str]:
    if not risks and not watches:
        return ["- Send the report after a normal tracking spot-check."]

    lines: list[str] = []
    for item in risks[:3]:
        lines.append(f"- Investigate {item.row.metric} in {item.row.source}. {item.change.reason}.")
    for item in watches[:2]:
        lines.append(f"- Confirm launch context for {item.row.metric} before presenting it as a trend.")
    return lines


def _finding_sort_key(finding: Finding) -> tuple[int, str, str]:
    order = {"critical": 0, "warning": 1, "win": 2, "watch": 3, "stable": 4}
    return (order.get(finding.change.severity, 9), finding.row.channel, finding.row.metric)
