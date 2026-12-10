# SafeTI: Analytics and Instrumentation Spec

v1.0 · Aug 2026 · Owner: Product

## 0. How to use this doc

This doc is the tracking source of truth. Product, engineering, data and partner platforms all track the **same** events and properties.

- If an event is **not** in this doc, assume it **does not get sent**.
- If an event **is** in this doc, send it **exactly** as written (same event name, same property names).
- The same nouns are reused across analytics events, SafeTI Inside webhooks and Notion property names, so partners and our team never talk about different things with similar names.

## 1. North Star

### Protected Trader Weeks

**The cumulative number of weeks of active, fully paid cover delivered to distinct traders.**

```text
Protected Trader Weeks (period)
  = for each trader, each week in the period, count 1
    where policy_status = ACTIVE and premium for that week was collected
```

### Why this metric

| Candidate | Why rejected |
| --- | --- |
| Signups or downloads | Flattered by field days and free periods. Measures effort, not value |
| Policies sold | A policy that lapses in week three delivered almost nothing |
| Gross written premium | Grows if we push traders into a tier they cannot afford. Actively hostile to the customer |
| Traders covered today | A stock metric. Hides churn behind gross additions |
| Claims paid | Measures misfortune, not protection. Rises when we are doing badly at risk selection |

Protected Trader Weeks is a **flow** metric that only counts weeks that were actually paid for. Growing it requires acquisition, successful collection and retained belief at the same time, so no single function can move it alone.

### Input metric tree

| Level 1 | Level 2 | Owner |
| --- | --- | --- |
| New traders activated | Reach (demos, partner offers) and funnel conversion | Field and partnerships |
| Collection success rate | Rail mix (wallet vs card vs agent) and retry success rate | Payments engineering |
| Weeks retained per trader | Trust (claim promise index) and value (benefit relevance, upgrades) | Claims operations and product |

Every team owns exactly one branch.

### Counter metric: Claim Promise Index

**The percentage of settled claims paid within the SLA that SafeTI promised the trader at the moment of submission.**

Not the 60 day statutory ceiling under NIIRA 2025. The promise on the screen: 48 hours for a funeral advance, 72 hours for a catastrophe or hospital claim, 5 working days for an assessed individual loss.

> **Rule: if Protected Trader Weeks grows in a month while the Claim Promise Index falls below 85 percent, new enrolment pauses until it recovers.** Selling a promise faster than we can keep it is the failure mode that ends micro insurance companies, and the only way to prevent it is to write the stop rule down before the growth pressure arrives.

## 2. Event tracking taxonomy

### 2.1 Naming rules

Every event name is **`object_action`** in `snake_case`. The object comes first because it makes autocomplete and grouping useful, and because it forces a decision about what the noun actually is before anyone argues about the verb.

| Rule | Correct | Wrong |
| --- | --- | --- |
| Object first, then action | `policy_activated` | `activated_policy` |
| Lowercase snake_case only | `claim_evidence_added` | `ClaimEvidenceAdded`, `claim-evidence-added` |
| Past tense verbs. An event already happened | `premium_collected` | `collect_premium`, `premium_collecting` |
| One object per event. If you need "and", you need two events | `policy_bound` and `premium_collected` | `policy_bound_and_paid` |
| No abbreviations except the approved list: nin, otp, sms, kyc, sla, pos, ussd | `next_of_kin_added` | `nok_added` |
| Screen views are `screen_viewed` with a `screen_name` property. Never one event per screen | `screen_viewed { screen_name: "plan_picker" }` | `plan_picker_viewed` |
| Button clicks are `cta_clicked` with a `cta_id` property. Never one event per button | `cta_clicked { cta_id: "plan_picker_continue" }` | `continue_button_clicked` |
| Failures are their own event, never a property on the success event | `premium_failed` | `premium_collected { success: false }` |
| Never put an amount, a name or a NIN in the event name | `tier_selected { tier: "safeti_50" }` | `safeti_50_selected` |

The screen and CTA rules matter more than they look. Without them, a five person team generates 400 event names in four months and nobody can build a funnel because half the names are near duplicates. With them, the catalogue stays under 65 events and every new screen costs zero taxonomy work.

**Identifier convention.** `screen_name` is the Figma frame name, lowercased and snake cased. `cta_id` is `{screen_name}_{purpose}`. This is enforceable because the Figma frame name is the source of truth, so a designer renaming a frame creates a visible diff rather than a silent analytics break.

### 2.2 Properties on every event

| Property | Type | Notes |
| --- | --- | --- |
| `trader_ref` | string | Pseudonymous identifier. **Never** the NIN, phone number or name |
| `session_id` | string | |
| `surface` | enum | trader_app, partner_sdk, association_dashboard, partner_portal, ops_console, ussd, sms |
| `partner_ref` | string | Null for SafeTI Direct. Set for every SafeTI Inside event |
| `market_id` | string | The geofence identifier, not a free text market name |
| `language` | enum | pcm, en, yo, ig, ha |
| `app_version` | string | |
| `network_quality` | enum | offline, poor, good. Derived at send time |
| `occurred_at` | ISO 8601 | With a West Africa Time offset. Server time is authoritative for money events |
| `schema_version` | integer | Incremented when a property changes meaning |

**Rules on identity.** `trader_ref` is a random identifier mapped to the NIN only inside the identity service. NIN, BVN, phone number, full name, next of kin details, photographs and voice recordings never enter the analytics stream. This is a Nigeria Data Protection Act 2023 requirement, and it is also the reason we can share funnel data with a platform partner without a data sharing agreement covering personal data.

### 2.3 Event catalogue

The full catalogue lives in the Event Catalogue database in the SafeTI Notion workspace: sixty two events, each with an owner, the funnel it feeds and the decision it informs. An event without a decision attached to it gets deleted at the quarterly review.

### 2.4 Governance

| Rule | Detail |
| --- | --- |
| **Source of truth** | The Event Catalogue database. Not a spreadsheet, not a wiki page, not a Slack thread |
| **Adding an event** | Requires a name, an owner, a stated decision it informs, and the funnel or metric it feeds. Events without a decision attached are rejected |
| **Changing an event** | Property meaning changes require a schema_version increment. Names are never reused for a different meaning |
| **Deleting an event** | Quarterly review. Any event that has informed zero decisions in two quarters is deleted, not archived |
| **Enforcement** | A shared tracking library exports typed constants generated from the catalogue. A raw string cannot be passed to the tracking call |
| **Design linkage** | Every Figma frame carries the screen_name in its layer name and every interactive component carries its cta_id in the annotation layer. A screen without an annotated CTA does not pass design review |

## 3. Funnel analysis

Two acquisition funnels, because the two motions genuinely differ and averaging them hides everything interesting. Plus the claim funnel, which almost nobody instruments.

### 3.1 Funnel A: SafeTI Direct (association led)

| # | Stage | Event boundary | Target | Known failure mode |
| --- | --- | --- | --- | --- |
| 1 | Reached | Attends an association demonstration | n/a | Chairman schedules on a market day and nobody attends |
| 2 | Engaged | `signup_started` | 45% | The word insurance appears too early in the pitch |
| 3 | Verified | `otp_verified` | 88% | SMS does not reach inside a concrete market building |
| 4 | Identified | `kyc_completed` | 80% | NIN aggregator latency converts directly to abandonment |
| 5 | Chose | `tier_selected` | 92% | Choice paralysis. Watch tier_compared dwell time |
| 6 | Informed | `audio_summary_completed` | 95% | Required, so a low number means the audio is too long |
| 7 | Committed | `mandate_authorised` | 75% | **The largest single drop.** Bank mandate friction |
| 8 | **Activated** | `policy_activated` | 88% | First premium fails to clear |
| 9 | Retained 30d | Active at day 30 | 80% | |
| 10 | Retained 90d | Active at day 90 | 65% | |
| 11 | Advocated | `referral_redeemed` | 25% | |

**Compounded reach to activation: about 19 percent.** That number is the honest one and the one to improve.

### 3.2 Funnel B: SafeTI Inside (embedded)

| # | Stage | Event boundary | Target | Why it differs |
| --- | --- | --- | --- | --- |
| 1 | Offered | `offer_shown` | n/a | Impression is free and infinitely repeatable |
| 2 | Interested | `cta_clicked` on the offer | 8% | Low, but the denominator is enormous |
| 3 | Chose | `tier_selected` | 70% | Identity already known, so no signup or KYC stage at all |
| 4 | Informed | `audio_summary_completed` | 90% | |
| 5 | Committed | `mandate_authorised` (wallet) | **92%** | **The whole thesis.** One tap, not a bank redirect |
| 6 | **Activated** | `policy_activated` | 95% | Balance is already present |
| 7 | Retained 30d | Active at day 30 | 82% | Wallet collection beats card collection |
| 8 | Retained 90d | Active at day 90 | 68% | |

**Compounded offer to activation: about 4.4 percent.** Far lower in rate and far higher in absolute volume, at roughly a third of the acquisition cost.

### 3.3 Funnel C: Claims (most important for trust)

Most insurance analytics stops at purchase. The claim funnel is where trust is built or destroyed, and it is the only funnel where a drop off is a moral problem rather than a commercial one.

| # | Stage | Event boundary | Target | What a drop means |
| --- | --- | --- | --- | --- |
| 1 | Triggered | A covered event occurs | n/a | Unobservable directly. Estimated from expected incidence |
| 2 | Initiated | `claim_started` | n/a | **Traders who suffer a loss and never file are our worst failure.** Compare filed claims against modelled expected claims by market |
| 3 | Evidenced | `claim_evidence_added` | 90% | The evidence requirement is too hard |
| 4 | Submitted | `claim_submitted` | 95% | |
| 5 | Attested | `claim_attestation_received` | 92% within 24h | The officer is unreachable or unwilling |
| 6 | Decided | approved or declined | 100% within SLA | |
| 7 | Approved | `claim_approved` divided by decided | **85%** | Below 85 percent means the product is mis designed, not that customers are fraudulent |
| 8 | Paid | `claim_paid` | 100% within 24h of approval | Disbursement rail failure |
| 9 | Published | Entry appears on the claims wall | 100% | |

Stage 2 is the one to watch. A market with far fewer claims than the model predicts is not a market with lucky traders. It is a market where people do not know they can claim, or do not believe filing is worth the effort.

### 3.4 Where funnels get built

Funnel definitions are mapped in workshops on the SafeTI Miro board, one frame per funnel, with drop off percentages written on the connector between stages and the failure hypothesis beside it. The board is where the team argues. The Notion workspace is what the code reads from.

## 4. Cohort retention

### 4.1 Cohort definition

**Cohorts are defined by activation week, never by signup week.** A trader who signs up and never pays has not been acquired and must not appear in a retention curve. Including them makes every cohort look worse and, more dangerously, makes a bad collection month look like a bad product month.

Cohort key: `activation_week` x `channel` x `market_id` x `tier` x `partner_ref`.

### 4.2 Retention definition

A trader is **retained in week N** if their policy status is ACTIVE and premium for week N was collected. Grace counts as retained. Lapse does not.

### 4.3 The cuts we watch

| Curve | Question it answers |
| --- | --- |
| Overall weekly retention, weeks 1 to 52 | Does the curve flatten, and where |
| By channel: association, embedded, referral | Does the embedded cohort retain as well as the field cohort. If not, the entire Phase 3 thesis is wrong |
| By tier | Is SafeTI 100 aspirational churn or genuine willingness to pay |
| By payment rail | Wallet against direct debit against POS agent |
| By collection cadence | Weekly against daily |
| By market | Isolates a bad chairman from a bad product |
| **Claim experience cohorts** | **The most important cut we run.** Filed and paid, against filed and declined, against never filed |

The claim experience cut is where the trust thesis is proven or disproven. If traders who received a payout retain at 90 percent while traders who never claimed retain at 60 percent, the product works and the claims wall is the growth engine. If traders who were declined churn at 95 percent, decline communication is the highest leverage thing to fix in the company.

### 4.4 Retention targets

| Week | Association cohort | Embedded cohort |
| --- | --- | --- |
| 4 | 85% | 88% |
| 12 | 65% | 68% |
| 26 | 52% | 56% |
| 52 | 40% | 45% |

Flattening above 40 percent at week 52 is the condition for the business working. Below that, lifetime value does not cover acquisition cost at any realistic channel mix.

### 4.5 Cohort Quality Index

One derived number per cohort so cohorts can be ranked without staring at fifty curves:

```text
Cohort Quality Index = week 12 retention
                       x first attempt collection success
                       x (1 minus complaint rate)
                       x 100
```

Any cohort scoring below 40 gets a root cause review inside a week.

## 5. Guardrails

Metrics with a band. A breach triggers a named action, not a discussion.

| Metric | Acceptable band | Action on breach |
| --- | --- | --- |
| Claims ratio | 50% to 70% | Below 50: benefits too thin, escalate to reprice at renewal. Above 70: notify the panel and freeze new binding in the affected market |
| Blended acquisition cost | Below ₦900 year 1, below ₦750 year 2 | Kill the offending channel within one cohort |
| First attempt collection success | Above 70% | Payments engineering incident. Rail mix reviewed within 48 hours |
| Monthly lapse rate | Below 8% | Grace communication review |
| Claim Promise Index | Above 90% | Below 85 percent, enrolment pauses |
| Claim approval rate | Above 85% | Below it, product design review, not a fraud investigation |
| Complaints resolved within 14 days | 100% | Statutory. Any miss is escalated to the board |
| Fraud rate | Below 2% of claims | Above it, tighten velocity checks before tightening the customer experience |
| Per market exposure against cap | Below 100% | Binding blocked automatically at 100%, alert raised at 80% |
| Concentration in one local government area | Below 35% of the book | Redirect field and partner acquisition |
| Partner webhook delivery | Above 99.5% | Partner engineering alerted automatically |

## 6. Reporting cadence

| Artefact | Frequency | Audience | Contents |
| --- | --- | --- | --- |
| Ops scorecard | Daily | Operations | Claims in SLA, collection success, catastrophe watch |
| Growth review | Weekly | Product, growth, partnerships | Protected Trader Weeks, both funnels, cohort curve for the newest four cohorts |
| Panel pack | Monthly | Insurer panel | Claims ratio by market and tier, exposure against caps, loss development, complaints |
| Regulatory return | As required | NAICOM | Policy register, claims register, complaints register |
| Public claims report | Annual | Everyone | Every claim filed, paid and declined, with reasons and days to settle |

That last row is a strategic choice rather than a compliance one. No Nigerian retail insurer publishes a full claims report. Publishing one is cheap, unfakeable and directly attacks the single objection that blocks the category.

## 7. Tooling

| Layer | Choice | Rationale |
| --- | --- | --- |
| Event collection | PostHog for the pilot, Mixpanel or Amplitude at scale | The event schema above is portable across all three, which is the point of writing it down first |
| Warehouse | Managed Postgres for the pilot, a columnar warehouse at Phase 3 | The policy ledger and the event stream must be joinable. Retention analysis that cannot join to premium collection is decoration |
| Transformation | Version controlled SQL models producing one canonical trader_weeks table | Protected Trader Weeks is computed once and read everywhere |
| Payments telemetry | Failure reason codes normalised across every rail into one taxonomy | Different processors return different codes for the same failure. Normalising them is where the collection improvements come from |
| Qualitative loop | Post claim voice note survey, monthly chairman debrief, quarterly partner review | Numbers say what happened. Only the voice notes say why |
| Documentation | Notion | Queryable, permissioned, and the place a new joiner reads first |
| Design linkage | Figma frame names as the screen_name source of truth | Analytics and design cannot drift |
| Workshop and modelling | Miro, for funnel mapping, the service blueprint and the assumption map | Workshops happen on a canvas, not in a document |

The linkage is the point. A screen exists in Figma, its name becomes the screen_name property in the Event Catalogue, engineering imports the generated constant, the event lands in the warehouse, and the funnel that reads it was drawn on the Miro board in the workshop where the screen was designed. Nothing in that chain requires a human to remember a string.
