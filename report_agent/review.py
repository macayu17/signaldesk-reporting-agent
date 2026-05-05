from __future__ import annotations

from dataclasses import asdict, dataclass

from .metrics import Finding


OWNER_BY_CHANNEL = {
    "seo": "SEO owner",
    "paid search": "Paid search owner",
    "paid social": "Paid social owner",
    "crm": "CRM owner",
    "tracking": "Analytics owner",
    "website": "Web owner",
}


@dataclass(frozen=True)
class SendGate:
    status: str
    label: str
    reason: str
    owners: list[str]
    estimated_manual_minutes_saved: int

    def to_dict(self) -> dict:
        return asdict(self)


def build_send_gate(findings: list[Finding]) -> SendGate:
    blockers = [item for item in findings if item.change.severity in {"critical", "watch"}]
    warnings = [item for item in findings if item.change.severity == "warning"]
    owners = sorted({_owner_for(item.row.channel) for item in blockers + warnings})
    estimated_minutes = _estimate_manual_minutes_saved(len(findings))

    if blockers:
        return SendGate(
            status="blocked",
            label="Blocked",
            reason=f"{len(blockers)} item{'s' if len(blockers) != 1 else ''} need human context before sending.",
            owners=owners,
            estimated_manual_minutes_saved=estimated_minutes,
        )

    if warnings:
        return SendGate(
            status="review_required",
            label="Review Required",
            reason=f"{len(warnings)} warning item{'s' if len(warnings) != 1 else ''} should be checked before sending.",
            owners=owners,
            estimated_manual_minutes_saved=estimated_minutes,
        )

    return SendGate(
        status="ready",
        label="Ready",
        reason="No risk items detected. A normal tracking spot-check is still recommended.",
        owners=[],
        estimated_manual_minutes_saved=estimated_minutes,
    )


def _owner_for(channel: str) -> str:
    return OWNER_BY_CHANNEL.get(channel.lower(), "Account owner")


def _estimate_manual_minutes_saved(metric_count: int) -> int:
    # Rough agency math: 3 minutes to pull/check each metric plus 20 minutes to draft and QA the first pass.
    return (metric_count * 3) + 20
