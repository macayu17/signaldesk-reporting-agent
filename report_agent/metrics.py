from __future__ import annotations

import csv
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


REQUIRED_COLUMNS = {
    "client",
    "source",
    "channel",
    "metric",
    "unit",
    "previous_week",
    "current_week",
    "good_direction",
    "warn_threshold",
    "critical_threshold",
}


@dataclass(frozen=True)
class MetricRow:
    client: str
    source: str
    channel: str
    metric: str
    unit: str
    previous_week: float
    current_week: float
    good_direction: str
    warn_threshold: float
    critical_threshold: float
    note: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class MetricChange:
    metric: str
    unit: str
    previous: float
    current: float
    absolute_delta: float
    percent_delta: float | None
    direction: str
    severity: str
    reason: str

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class Finding:
    row: MetricRow
    change: MetricChange
    reviewer_note: str

    def to_dict(self) -> dict:
        return {
            "row": self.row.to_dict(),
            "change": self.change.to_dict(),
            "reviewer_note": self.reviewer_note,
        }


def discover_csv_files(input_dir: Path) -> list[Path]:
    if not input_dir.exists():
        raise FileNotFoundError(f"Input directory not found: {input_dir}")
    files = sorted(path for path in input_dir.glob("*.csv") if path.is_file())
    if not files:
        raise FileNotFoundError(f"No CSV files found in {input_dir}")
    return files


def load_metric_rows(paths: Iterable[Path]) -> list[MetricRow]:
    rows: list[MetricRow] = []
    for path in paths:
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            fieldnames = set(reader.fieldnames or [])
            missing = REQUIRED_COLUMNS - fieldnames
            if missing:
                missing_text = ", ".join(sorted(missing))
                raise ValueError(f"{path.name} is missing required columns: {missing_text}")

            for line_number, raw in enumerate(reader, start=2):
                if not any((value or "").strip() for value in raw.values()):
                    continue
                rows.append(_parse_metric_row(path, line_number, raw))

    if not rows:
        raise ValueError("Metric exports were valid CSV files, but no metric rows were found")
    return rows


def _parse_metric_row(path: Path, line_number: int, raw: dict[str, str | None]) -> MetricRow:
    def text(name: str) -> str:
        value = (raw.get(name) or "").strip()
        if not value:
            raise ValueError(f"{path.name}:{line_number} has an empty {name} value")
        return value

    def number(name: str) -> float:
        value = text(name).replace(",", "")
        try:
            return float(value)
        except ValueError as exc:
            raise ValueError(f"{path.name}:{line_number} has a non-numeric {name} value: {value}") from exc

    good_direction = text("good_direction").lower()
    if good_direction not in {"up", "down", "neutral"}:
        raise ValueError(
            f"{path.name}:{line_number} has invalid good_direction {good_direction}. Use up, down, or neutral"
        )

    return MetricRow(
        client=text("client"),
        source=text("source"),
        channel=text("channel"),
        metric=text("metric"),
        unit=text("unit").lower(),
        previous_week=number("previous_week"),
        current_week=number("current_week"),
        good_direction=good_direction,
        warn_threshold=number("warn_threshold"),
        critical_threshold=number("critical_threshold"),
        note=(raw.get("note") or "").strip(),
    )


def classify_metric_change(
    metric: str,
    unit: str,
    previous: float,
    current: float,
    good_direction: str,
    warn_threshold: float,
    critical_threshold: float,
) -> MetricChange:
    absolute_delta = current - previous
    direction = _direction(absolute_delta)

    if previous == 0:
        severity = "watch" if current != 0 else "stable"
        reason = f"{metric} has no prior-week baseline, so percent growth would be misleading"
        return MetricChange(metric, unit, previous, current, absolute_delta, None, direction, severity, reason)

    percent_delta = absolute_delta / abs(previous)
    movement = abs(percent_delta)

    if good_direction == "up":
        severity = _severity_for_signed_delta(percent_delta, warn_threshold, critical_threshold)
    elif good_direction == "down":
        severity = _severity_for_signed_delta(-percent_delta, warn_threshold, critical_threshold)
    else:
        severity = "watch" if movement >= warn_threshold else "stable"

    if severity == "critical":
        reason = f"{metric} moved against target by {movement:.1%}"
    elif severity == "warning":
        reason = f"{metric} moved against target by {movement:.1%}"
    elif severity == "win":
        reason = f"{metric} improved by {movement:.1%}"
    elif severity == "watch":
        reason = f"{metric} changed by {movement:.1%} and should be explained"
    else:
        reason = f"{metric} stayed within the normal weekly band"

    return MetricChange(metric, unit, previous, current, absolute_delta, percent_delta, direction, severity, reason)


def classify_row(row: MetricRow) -> Finding:
    change = classify_metric_change(
        metric=row.metric,
        unit=row.unit,
        previous=row.previous_week,
        current=row.current_week,
        good_direction=row.good_direction,
        warn_threshold=row.warn_threshold,
        critical_threshold=row.critical_threshold,
    )
    return Finding(row=row, change=change, reviewer_note=_reviewer_note(row, change))


def _severity_for_signed_delta(improvement_delta: float, warn_threshold: float, critical_threshold: float) -> str:
    if improvement_delta <= -critical_threshold:
        return "critical"
    if improvement_delta <= -warn_threshold:
        return "warning"
    if improvement_delta >= warn_threshold:
        return "win"
    return "stable"


def _direction(delta: float) -> str:
    if delta > 0:
        return "up"
    if delta < 0:
        return "down"
    return "flat"


def _reviewer_note(row: MetricRow, change: MetricChange) -> str:
    if change.percent_delta is None:
        return "Human should verify the launch or tracking context because there is no prior-week baseline."
    if change.severity == "critical":
        return "Human review required before this goes to the client. Confirm root cause and owner."
    if change.severity == "warning":
        return "Add context before sending. The movement is material but not severe enough to escalate alone."
    if change.severity == "win":
        return "Safe to include as a win after checking that tracking and attribution did not change."
    return "No manual escalation needed unless account context says otherwise."


def format_number(value: float, unit: str) -> str:
    if unit == "currency":
        return f"${value:,.0f}"
    if unit == "percent":
        return f"{value:.1%}"
    if value.is_integer():
        return f"{int(value):,}"
    return f"{value:,.2f}"
