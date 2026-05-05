# Internal Review Notes: Acme SaaS

Week ending: 2026-05-04

## Send Gate
- Status: Blocked
- Reason: 4 items need human context before sending.
- Estimated manual time saved: 56 minutes

## Owner Queue
- Analytics owner
- CRM owner
- Paid search owner
- Paid social owner
- SEO owner

## Human review required
- HubSpot / No Show Rate: No Show Rate moved against target by 50.0%. Human review required before this goes to the client. Confirm root cause and owner.
  Context from export: Calendar reminder emails were paused during migration
- LinkedIn Ads / Cost per Lead: Cost per Lead moved against target by 28.2%. Human review required before this goes to the client. Confirm root cause and owner.
  Context from export: Audience expansion added cheaper clicks but weaker leads
- Google Search Console / Organic Clicks: Organic Clicks moved against target by 32.5%. Human review required before this goes to the client. Confirm root cause and owner.
  Context from export: Two high-value comparison pages lost rankings
- Google Search Console / Organic CTR: Organic CTR moved against target by 22.6%. Add context before sending. The movement is material but not severe enough to escalate alone.
  Context from export: Impressions rose but titles did not win the click
- Manual QA / Tagged Campaign Coverage: Tagged Campaign Coverage moved against target by 24.5%. Add context before sending. The movement is material but not severe enough to escalate alone.
  Context from export: One paid social launch used unapproved UTMs
- Google Ads / Conversions: Conversions has no prior-week baseline, so percent growth would be misleading. Human should verify the launch or tracking context because there is no prior-week baseline.
  Context from export: New competitor campaign launched with no prior baseline

## All Metric Checks
- [critical] HubSpot No Show Rate rose 50.0%, from 18.0% to 27.0%. Calendar reminder emails were paused during migration
- [critical] LinkedIn Ads Cost per Lead rose 28.2%, from $188 to $241. Audience expansion added cheaper clicks but weaker leads
- [critical] Google Search Console Organic Clicks fell 32.5%, from 1,200 to 810. Two high-value comparison pages lost rankings
- [warning] Google Search Console Organic CTR fell 22.6%, from 3.1% to 2.4%. Impressions rose but titles did not win the click
- [warning] Manual QA Tagged Campaign Coverage fell 24.5%, from 94.0% to 71.0%. One paid social launch used unapproved UTMs
- [win] HubSpot SQLs rose 44.4%, from 9 to 13. Sales accepted more leads from paid search
- [win] Google Ads Cost per Lead fell 19.6%, from $92 to $74. Lead quality unchanged in CRM spot check
- [win] GA4 Engaged Sessions rose 15.6%, from 6,100 to 7,050. Engagement rate held while traffic grew
- [win] GA4 Sessions rose 18.0%, from 10,000 to 11,800. Landing page refresh went live on Monday
- [watch] Google Ads Conversions moved from 0 to 12. The agent did not calculate growth because there is no prior-week baseline.
- [stable] Google Ads Spend rose 5.9%, from $6,800 to $7,200. Budget stayed inside weekly guardrail
- [stable] GA4 Demo Requests fell 7.1%, from 42 to 39. Demo form conversion softened after traffic mix shifted

## Production Notes
- Replace CSV files with GA4, Search Console, Google Ads, and CRM API pulls.
- Keep deterministic validation before the LLM step so bad data is caught before narrative generation.
- Use the LLM only for wording and synthesis. Do not let it invent numbers or change metric classifications.
