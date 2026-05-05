# SignalDesk Reporting Agent

Prototype for Intern 011. It automates the first pass of weekly client reporting.

Input: CSV exports from analytics and ad tools.
Output: client draft report, internal review notes, send gate decision, JSON evidence payload, and an LLM prompt.

## Run

Requirements: Python 3.10+.

```bash
python demo.py
```

This writes files to `outputs/`.

Run tests:

```bash
python -m unittest discover -s tests -v
```

Run with CLI:

```bash
python -m report_agent.cli --input data/sample --out outputs --client "Acme SaaS" --week 2026-05-04
```

## What It Checks

- required columns and numeric fields
- week-over-week deltas
- metric direction logic (for example, lower CPL is better)
- zero-baseline handling (no fake percent growth)
- severity tags: `win`, `stable`, `watch`, `warning`, `critical`
- send gate: `Ready`, `Review Required`, `Blocked`
- owner routing for risk items

## Project Files

- `SUBMISSION.md`: written challenge response
- `demo.py`: one-command local demo
- `data/sample/weekly_metrics.csv`: realistic sample input
- `report_agent/`: core logic
- `tests/test_report_agent.py`: regression tests
- `outputs/`: generated demo artifacts

## Limits

- Uses CSV input only in this prototype
- No live API connectors yet
- Thresholds are static per row, not learned from client history
