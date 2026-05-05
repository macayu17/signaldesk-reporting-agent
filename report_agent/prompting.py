from __future__ import annotations


def render_llm_draft_prompt(client: str, week_ending: str, payload_json: str) -> str:
    return f"""# LLM Draft Prompt

You are helping an account manager draft a weekly client performance report.

Client: {client}
Week ending: {week_ending}

Rules:
- Do not invent metrics, causes, channel names, dates, or recommendations.
- Use only the JSON evidence below.
- Preserve every metric classification from the JSON.
- If the JSON says a metric has no prior-week baseline, do not describe it as growth.
- Keep the tone direct, specific, and calm. Avoid hype.
- Mark anything with severity critical, warning, or watch as requiring human review.

Output:
1. A client-ready summary in 5 bullets or fewer.
2. A short account-team review checklist.
3. Three follow-up questions for the human owner.

JSON evidence:

```json
{payload_json}
```
"""
