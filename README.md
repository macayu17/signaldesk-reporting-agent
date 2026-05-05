# SignalDesk Reporting Agent

Working prototype for Intern 011. It agentifies weekly client reporting by turning CSV marketing exports into a client report, internal review queue, send gate, JSON evidence payload, and guarded LLM prompt.

The important choice: this is not a prose generator first. It is a data-quality and decision-gate agent first. The LLM is only useful after the numbers are validated.

## Quick Demo

Requirements: Python 3.10 or newer. No third-party packages are needed.

```bash
python demo.py
```

Generated files:

- `outputs/acme-saas-weekly-report.md`: client-ready draft
- `outputs/acme-saas-internal-review.md`: human review checklist, owner queue, and time-saved estimate
- `outputs/acme-saas-report-payload.json`: structured evidence
- `outputs/acme-saas-llm-draft-prompt.md`: production LLM handoff prompt

Run as a CLI:

```bash
python -m report_agent.cli --input data/sample --out outputs --client "Acme SaaS" --week 2026-05-04
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## What It Does

Given CSV exports from marketing tools, the agent:

1. Loads weekly metrics for one client.
2. Validates required columns and numeric fields.
3. Compares current week against previous week.
4. Classifies each metric as `win`, `stable`, `watch`, `warning`, or `critical`.
5. Handles zero-baseline metrics without fake percent growth.
6. Creates a send gate: `Ready`, `Review Required`, or `Blocked`.
7. Routes risk items to channel owners.
8. Writes a client-facing report.
9. Writes internal review notes.
10. Writes a JSON evidence payload.
11. Writes a guarded LLM prompt for the final narrative pass.

## Rubric Fit

Proof of building:

- Portfolio hub: `https://ayushh.in`
- GitHub: `https://github.com/macayu17`
- Strongest single build referenced in the written answer: `https://github.com/macayu17/ipl-auction-arena`
- Selected live demos from the portfolio: `https://attendly.ayushh.in`, `https://equityflow.ayushh.in`, `https://vector.ayushh.in`, `https://gridpulse.ayushh.in`, `https://occasio.ayushh.in`
- Healthcare ML/RAG demo: `https://huggingface.co/spaces/Penguindrum920/Parkinson_Disease_Assesment_Portal`

Builder instinct:

- The prototype runs locally with `python demo.py`.
- The repo includes sample data, generated outputs, and tests.
- No API keys or paid services are needed to inspect the core workflow.

Agent design quality:

- Data flow is explicit: validate, parse, classify, route, report, prompt.
- Edge cases are handled in code: missing columns, bad baselines, target direction, duplicate metric names, and risky sends.
- Human review is built into the product, not added as a vague note.

Creative framing:

- The workflow is reframed from "write a report" to "decide whether a report is safe to send."
- The send gate and owner queue make the agent useful before the final prose step.

AI fluency:

- Deterministic code handles math and validation.
- The LLM receives a locked JSON payload and strict rules.
- The prompt blocks invented metrics, invented causes, and fake growth claims.

Communication:

- `SUBMISSION.md` is the written challenge answer.
- This README is the demo walkthrough.

## Sample Input

See `data/sample/weekly_metrics.csv`.

Each row includes:

- client
- source
- channel
- metric
- unit
- previous week value
- current week value
- direction that counts as good
- warning and critical thresholds
- optional account-team context

## Production Version

A production version would replace CSV loading with API connectors:

- GA4 Data API for traffic and conversion metrics
- Google Search Console API for search clicks, impressions, CTR, and query/page changes
- Google Ads API for spend, CPL, conversion volume, and campaign status
- HubSpot or Salesforce for lead quality and sales acceptance
- Slack for internal review requests
- Gmail or HubSpot sequences for approved client sends

Production flow:

1. API pulls write raw metrics into a warehouse table.
2. A validation job checks freshness, schema, tracking coverage, and outliers.
3. The classification engine creates findings, send gate, and owner queue.
4. The LLM receives only the approved JSON payload.
5. A human approves risk items before the client email is sent.
6. Every sent report stores the data snapshot, prompt, final copy, and approver.

## Known Limits

This prototype does not connect to live marketing APIs. That is intentional for a short challenge demo. The harder judgment is not OAuth setup. The harder judgment is deciding what the agent is allowed to automate and what it must escalate.

The prototype uses fixed thresholds per metric row. In production, thresholds should be client-specific and tuned from historical volatility.
