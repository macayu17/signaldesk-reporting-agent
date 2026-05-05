# Intern 011 Submission: Agentify It

## Part 1: Pick Your Domain

I want to work in engineering and automation. The work I enjoy most is taking a messy repeated process and turning it into a tool people can trust. That means separating rules from judgment, building the boring validation layer, and making the human review step sharper instead of pretending everything should be fully automated.

Single Grain stands out because the company is trying to become a tech-enabled services company, not just an agency that occasionally uses AI. The brief says interns are already building social media agents and SEO automation pipelines. That is exactly the kind of internship I want. I would rather ship a rough internal tool that saves people time than sit near a workflow that everyone knows is repetitive and leave it untouched.

My broader project work is collected at `https://ayushh.in`, with live links and GitHub links for multiple builds. The strongest single project is a realtime IPL auction platform: `https://github.com/macayu17/ipl-auction-arena`. It has role-based admin and team consoles, live bidding, purse tracking, squad views, CSV player imports, Supabase auth, Supabase Postgres, realtime broadcasts, and an optional Redis plus JWT event stream for lower-latency auction updates. I have also built automation-adjacent projects like a CDLI MCP server for structured AI tool access (`https://github.com/macayu17/cdli-mcp-server`) and SENTINEL, a market microstructure simulator with WebSockets and prediction modules (`https://github.com/macayu17/SENTINEL`). The common thread is that I like turning workflows into working systems.

## Part 2: Agentify a Manual Workflow

### Workflow Chosen: Weekly Client Reporting

The brief describes a junior marketer spending 4 hours every Monday pulling data from GA4, Search Console, ad platforms, and sheets, then writing bullets for 8 clients. I picked this workflow because the obvious answer is wrong. The problem is not only report writing. The real problem is deciding whether the report is safe to send.

A useful reporting agent should not just make prose. It should act like a first-pass analyst and traffic controller:

1. Pull or receive the numbers.
2. Check whether the data is valid.
3. Spot material changes.
4. Explain what needs human context.
5. Block risky reports from being sent blindly.
6. Route the right questions to the right owner.

I built that prototype here as SignalDesk Reporting Agent.

Run it:

```bash
python demo.py
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The demo reads realistic CSV exports from `data/sample/weekly_metrics.csv` and writes:

- `outputs/acme-saas-weekly-report.md`: client-facing draft
- `outputs/acme-saas-internal-review.md`: account-team review notes
- `outputs/acme-saas-report-payload.json`: structured evidence
- `outputs/acme-saas-llm-draft-prompt.md`: guarded prompt for a production LLM pass

### What The Agent Does

1. Discovers CSV exports for the selected client.
2. Validates required fields like source, channel, metric, previous week, current week, target direction, and thresholds.
3. Converts metric values into typed numbers.
4. Calculates week-over-week absolute and percent changes.
5. Classifies every metric as `win`, `stable`, `watch`, `warning`, or `critical`.
6. Handles zero-baseline metrics without fake growth math.
7. Creates a send gate: `Ready`, `Review Required`, or `Blocked`.
8. Routes unresolved items to owners like SEO, paid social, CRM, analytics, or web.
9. Writes the client report, internal review notes, JSON payload, and LLM prompt.

The demo result is intentionally not all-green. It catches an SEO click drop, LinkedIn CPL spike, CRM no-show problem, tracking coverage drop, and a zero-baseline conversion launch. The report is marked `Blocked` until a human reviews the risky items. That is the agent doing useful work instead of pretending confidence it does not have.

### Architecture

Prototype:

```text
CSV exports
  -> schema validator
  -> metric parser
  -> week-over-week classifier
  -> send gate and owner router
  -> client Markdown report
  -> internal review notes
  -> JSON evidence payload
  -> guarded LLM prompt
```

Production version:

```text
GA4 + Search Console + Google Ads + HubSpot
  -> scheduled extractor
  -> raw warehouse snapshot
  -> freshness and schema checks
  -> deterministic metric scoring
  -> send gate and owner routing
  -> LLM narrative pass using locked JSON only
  -> human approval queue
  -> Slack or client email delivery
  -> audit log of data, prompt, final copy, and approver
```

I would use Python for the analysis layer because the math and guardrails should be boring, testable, and easy to schedule. I would use GA4 Data API, Google Search Console API, Google Ads API, and HubSpot API for live data. The LLM would only get a locked JSON payload after validation. Its job would be wording, synthesis, and follow-up questions. It would not calculate metrics, decide if tracking is valid, or change budget recommendations.

### What Stays Human

Strategy stays human. If organic clicks fall, the agent can flag it, but the account owner decides whether the response is a title rewrite, internal links, content refresh, client expectation reset, or waiting for more data.

Client tone stays human. Some clients want blunt reporting. Some need careful context. The agent can draft the first version, but the account manager approves the final message.

Budget changes stay human unless a client has approved hard rules. The agent can say LinkedIn CPL rose 28.2 percent. It should not pause the campaign by itself.

Root cause stays human for risky metrics. If tracking coverage drops or no-show rate jumps, someone has to check whether the cause is real performance, broken UTMs, CRM workflow, or a migration side effect.

### Edge Cases

- Missing columns: fail fast and name the missing field.
- Non-numeric values: reject the row instead of treating bad data as zero.
- Zero baselines: refuse misleading percent growth.
- Direction-sensitive metrics: lower CPL is good, higher sessions are good, spend is neutral unless it leaves guardrails.
- Duplicate metric names across channels: include source names so paid search CPL and LinkedIn CPL do not collapse into one vague line.
- API failures in production: retry, then mark the report incomplete rather than sending partial data.
- Tracking taxonomy changes: campaign coverage is treated as a reportable quality metric.
- LLM hallucination: the prompt says not to invent metrics, causes, channel names, dates, or recommendations.
- Weird client context: risk items go to internal review before anything is sent.

### What It Handles Well And Where It Breaks

It handles the core workflow: metric ingestion, validation, week-over-week analysis, report drafting, human review routing, and prompt handoff. It is deliberately runnable without API keys and uses only Python standard library, which makes it easy to inspect.

It does not connect to live APIs yet. It also uses row-level thresholds instead of learning client-specific volatility from history. If I had another day, I would add API connectors and a client profile file that stores normal ranges by metric. If I had another week, I would add historical alert usefulness tracking so the agent learns which alerts are noise.

## Part 3: The Meta Question

The most tedious repetitive thing I have done recently is checking whether different projects are ready to run or deploy. It is always the same loop: install dependencies, find missing environment variables, run the build, inspect the first real error, update setup notes, and repeat for the next repo. I would agentify that with a repo-readiness agent that detects the stack, reads README and env examples, runs safe validation commands, summarizes blockers, and writes the exact next command instead of making me rediscover the setup path every time. The human should still approve secrets, deployments, and destructive database actions.
