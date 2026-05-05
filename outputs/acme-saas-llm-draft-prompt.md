# LLM Draft Prompt

You are helping an account manager draft a weekly client performance report.

Client: Acme SaaS
Week ending: 2026-05-04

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
{
  "client": "Acme SaaS",
  "client_slug": "acme-saas",
  "findings": [
    {
      "change": {
        "absolute_delta": 1800.0,
        "current": 11800.0,
        "direction": "up",
        "metric": "Sessions",
        "percent_delta": 0.18,
        "previous": 10000.0,
        "reason": "Sessions improved by 18.0%",
        "severity": "win",
        "unit": "count"
      },
      "reviewer_note": "Safe to include as a win after checking that tracking and attribution did not change.",
      "row": {
        "channel": "Website",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 11800.0,
        "good_direction": "up",
        "metric": "Sessions",
        "note": "Landing page refresh went live on Monday",
        "previous_week": 10000.0,
        "source": "GA4",
        "unit": "count",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": 950.0,
        "current": 7050.0,
        "direction": "up",
        "metric": "Engaged Sessions",
        "percent_delta": 0.1557377049180328,
        "previous": 6100.0,
        "reason": "Engaged Sessions improved by 15.6%",
        "severity": "win",
        "unit": "count"
      },
      "reviewer_note": "Safe to include as a win after checking that tracking and attribution did not change.",
      "row": {
        "channel": "Website",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 7050.0,
        "good_direction": "up",
        "metric": "Engaged Sessions",
        "note": "Engagement rate held while traffic grew",
        "previous_week": 6100.0,
        "source": "GA4",
        "unit": "count",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": -3.0,
        "current": 39.0,
        "direction": "down",
        "metric": "Demo Requests",
        "percent_delta": -0.07142857142857142,
        "previous": 42.0,
        "reason": "Demo Requests stayed within the normal weekly band",
        "severity": "stable",
        "unit": "count"
      },
      "reviewer_note": "No manual escalation needed unless account context says otherwise.",
      "row": {
        "channel": "Website",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 39.0,
        "good_direction": "up",
        "metric": "Demo Requests",
        "note": "Demo form conversion softened after traffic mix shifted",
        "previous_week": 42.0,
        "source": "GA4",
        "unit": "count",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": -390.0,
        "current": 810.0,
        "direction": "down",
        "metric": "Organic Clicks",
        "percent_delta": -0.325,
        "previous": 1200.0,
        "reason": "Organic Clicks moved against target by 32.5%",
        "severity": "critical",
        "unit": "count"
      },
      "reviewer_note": "Human review required before this goes to the client. Confirm root cause and owner.",
      "row": {
        "channel": "SEO",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 810.0,
        "good_direction": "up",
        "metric": "Organic Clicks",
        "note": "Two high-value comparison pages lost rankings",
        "previous_week": 1200.0,
        "source": "Google Search Console",
        "unit": "count",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": -0.006999999999999999,
        "current": 0.024,
        "direction": "down",
        "metric": "Organic CTR",
        "percent_delta": -0.2258064516129032,
        "previous": 0.031,
        "reason": "Organic CTR moved against target by 22.6%",
        "severity": "warning",
        "unit": "percent"
      },
      "reviewer_note": "Add context before sending. The movement is material but not severe enough to escalate alone.",
      "row": {
        "channel": "SEO",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 0.024,
        "good_direction": "up",
        "metric": "Organic CTR",
        "note": "Impressions rose but titles did not win the click",
        "previous_week": 0.031,
        "source": "Google Search Console",
        "unit": "percent",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": 400.0,
        "current": 7200.0,
        "direction": "up",
        "metric": "Spend",
        "percent_delta": 0.058823529411764705,
        "previous": 6800.0,
        "reason": "Spend stayed within the normal weekly band",
        "severity": "stable",
        "unit": "currency"
      },
      "reviewer_note": "No manual escalation needed unless account context says otherwise.",
      "row": {
        "channel": "Paid Search",
        "client": "Acme SaaS",
        "critical_threshold": 0.3,
        "current_week": 7200.0,
        "good_direction": "neutral",
        "metric": "Spend",
        "note": "Budget stayed inside weekly guardrail",
        "previous_week": 6800.0,
        "source": "Google Ads",
        "unit": "currency",
        "warn_threshold": 0.15
      }
    },
    {
      "change": {
        "absolute_delta": -18.0,
        "current": 74.0,
        "direction": "down",
        "metric": "Cost per Lead",
        "percent_delta": -0.1956521739130435,
        "previous": 92.0,
        "reason": "Cost per Lead improved by 19.6%",
        "severity": "win",
        "unit": "currency"
      },
      "reviewer_note": "Safe to include as a win after checking that tracking and attribution did not change.",
      "row": {
        "channel": "Paid Search",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 74.0,
        "good_direction": "down",
        "metric": "Cost per Lead",
        "note": "Lead quality unchanged in CRM spot check",
        "previous_week": 92.0,
        "source": "Google Ads",
        "unit": "currency",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": 12.0,
        "current": 12.0,
        "direction": "up",
        "metric": "Conversions",
        "percent_delta": null,
        "previous": 0.0,
        "reason": "Conversions has no prior-week baseline, so percent growth would be misleading",
        "severity": "watch",
        "unit": "count"
      },
      "reviewer_note": "Human should verify the launch or tracking context because there is no prior-week baseline.",
      "row": {
        "channel": "Paid Search",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 12.0,
        "good_direction": "up",
        "metric": "Conversions",
        "note": "New competitor campaign launched with no prior baseline",
        "previous_week": 0.0,
        "source": "Google Ads",
        "unit": "count",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": 53.0,
        "current": 241.0,
        "direction": "up",
        "metric": "Cost per Lead",
        "percent_delta": 0.28191489361702127,
        "previous": 188.0,
        "reason": "Cost per Lead moved against target by 28.2%",
        "severity": "critical",
        "unit": "currency"
      },
      "reviewer_note": "Human review required before this goes to the client. Confirm root cause and owner.",
      "row": {
        "channel": "Paid Social",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 241.0,
        "good_direction": "down",
        "metric": "Cost per Lead",
        "note": "Audience expansion added cheaper clicks but weaker leads",
        "previous_week": 188.0,
        "source": "LinkedIn Ads",
        "unit": "currency",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": 4.0,
        "current": 13.0,
        "direction": "up",
        "metric": "SQLs",
        "percent_delta": 0.4444444444444444,
        "previous": 9.0,
        "reason": "SQLs improved by 44.4%",
        "severity": "win",
        "unit": "count"
      },
      "reviewer_note": "Safe to include as a win after checking that tracking and attribution did not change.",
      "row": {
        "channel": "CRM",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 13.0,
        "good_direction": "up",
        "metric": "SQLs",
        "note": "Sales accepted more leads from paid search",
        "previous_week": 9.0,
        "source": "HubSpot",
        "unit": "count",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": 0.09000000000000002,
        "current": 0.27,
        "direction": "up",
        "metric": "No Show Rate",
        "percent_delta": 0.5000000000000001,
        "previous": 0.18,
        "reason": "No Show Rate moved against target by 50.0%",
        "severity": "critical",
        "unit": "percent"
      },
      "reviewer_note": "Human review required before this goes to the client. Confirm root cause and owner.",
      "row": {
        "channel": "CRM",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 0.27,
        "good_direction": "down",
        "metric": "No Show Rate",
        "note": "Calendar reminder emails were paused during migration",
        "previous_week": 0.18,
        "source": "HubSpot",
        "unit": "percent",
        "warn_threshold": 0.1
      }
    },
    {
      "change": {
        "absolute_delta": -0.22999999999999998,
        "current": 0.71,
        "direction": "down",
        "metric": "Tagged Campaign Coverage",
        "percent_delta": -0.24468085106382978,
        "previous": 0.94,
        "reason": "Tagged Campaign Coverage moved against target by 24.5%",
        "severity": "warning",
        "unit": "percent"
      },
      "reviewer_note": "Add context before sending. The movement is material but not severe enough to escalate alone.",
      "row": {
        "channel": "Tracking",
        "client": "Acme SaaS",
        "critical_threshold": 0.25,
        "current_week": 0.71,
        "good_direction": "up",
        "metric": "Tagged Campaign Coverage",
        "note": "One paid social launch used unapproved UTMs",
        "previous_week": 0.94,
        "source": "Manual QA",
        "unit": "percent",
        "warn_threshold": 0.1
      }
    }
  ],
  "send_gate": {
    "estimated_manual_minutes_saved": 56,
    "label": "Blocked",
    "owners": [
      "Analytics owner",
      "CRM owner",
      "Paid search owner",
      "Paid social owner",
      "SEO owner"
    ],
    "reason": "4 items need human context before sending.",
    "status": "blocked"
  },
  "week_ending": "2026-05-04"
}
```
