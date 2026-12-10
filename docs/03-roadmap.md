# SafeTI: Roadmap

**Horizon: 18 months** · organised around validation (learning), not feature shipping

## How to read this

Each phase is a test that answers one main question. If the answer is **yes**, we move forward. If the answer is **no**, we stop or pivot instead of continuing because we already started.

This roadmap is **not** a promise to ship features on exact dates. It's a plan to learn the biggest unknowns in the right order.

The biggest risk isn't technical. It's: **"Will a licensed Nigerian insurer underwrite correlated market fire on undocumented stock, paid via a geofenced index trigger?"** That's why Phase 0 has almost no product work.

The second biggest risk is regulatory, and we should get clarity in writing, not in the market. That's why Phase 0 runs legal and regulatory work in parallel.

## Phase overview

| Phase | Duration | Question being answered | Exit gate |
| --- | --- | --- | --- |
| **0: Prove it is possible** | Weeks 1 to 8 | Will anyone underwrite this, will the regulator allow the channel, and will any association host it | Signed underwriter term sheet, written NAICOM position, one association memorandum of understanding |
| **1: Prove they pay** | Weeks 9 to 20 | Will traders pay repeatedly for something they may never claim | 600 activated traders, 65 percent still paid up at week 12, one real claim paid publicly |
| **2: Prove it scales without us** | Weeks 21 to 34 | Does the model hold when a founder is not in the room | 6,000 traders across 3 markets, blended acquisition cost below ₦900, one catastrophe settlement executed end to end |
| **3: Prove it compounds** | Months 9 to 13 | Does embedded distribution beat field distribution | 30,000 traders, 2 live embedded partners, 30 percent of activations arriving through them |
| **4: Prove it travels** | Months 14 to 18 | Does the model work outside Lagos, outside markets, and outside a conventional contract | 120,000 traders, 2 additional states, SafeTI Takaful live |

## Phase 0: Prove it is possible

Weeks 1 to 8 · **we do not build the product yet**

| Track | Deliverable | Owner |
| --- | --- | --- |
| **Underwriting** | Approach 8 recapitalised mid tier insurers. Secure one lead plus two followers to a coinsurance term sheet with a per market aggregate cap | Founder |
| **Regulatory, blocking** | Written NAICOM clarification on whether association officers appointed as the lead insurer's agents fall outside the physical marketing prohibition. Confirm the partnering insurtech licence pathway and the pre registration interview timeline | Insurance Operations Officer and counsel |
| **Regulatory, parallel** | Incorporate with insurtech as the sole business object. Secure ₦10 million capital and a ₦100 million professional indemnity quote. Identify the two NAICOM approvable key officers | Founder |
| **Actuarial** | Obtain Lagos State Fire Service historical incident data. Reconstruct five years of market level events. Validate or replace the 0.88 percent catastrophe incidence assumption | Actuarial adviser |
| **Research** | Complete the 45 participant primary programme, including the three insurer and three platform interviews | Product |
| **Partnership** | Sign a memorandum of understanding with one market association of 1,500 to 3,000 members | Business development |
| **Platform, exploratory only** | Non binding conversations with two wallet platforms to size integration effort. No build | Partnerships |
| **Design** | Concept test card only. No application design | Product |

> **Kill criteria.** If no insurer will price a geofenced correlated fire layer after eight conversations, drop fire from the MVP and restart Phase 0 with hospital cash, death and funeral advance only.

## Phase 1: Prove they pay

Weeks 9 to 20 · one market · target 600 activated traders

Deliberately a **concierge MVP**. Heavily manual behind a thin digital front end. We are testing demand and payment behaviour, not our ability to write software.

| Built | Deliberately manual |
| --- | --- |
| Trader app: enrolment, plan picker, payment setup, cover status, claims wall (TA-01 to TA-14, TA-19) | Underwriting decisions, reviewed by hand |
| Claim submission with photo and voice note | Claims adjudication, human operations against a checklist |
| SMS notification pipeline | Association commission, calculated and paid manually |
| Simple operations view of policies and claims | Insurer reconciliation, a manual daily file |
| Event instrumentation from day one | Regulatory returns, assembled by hand |

**Also in this phase**

- A sponsored 30 day free period for the first cohort, funded as acquisition cost. This is the Ghana freemium mechanic and the fastest way to teach a category.
- Weekly on site presence in the market. This is research, not scale, and it is explicitly not repeatable.
- Publish every payout to the claims wall from the first day, including claims still in review.
- Run two collection cadences side by side, weekly and daily, as separate cohorts.

**Exit gate**

| Metric | Threshold |
| --- | --- |
| Traders activated | 600 |
| Active at day 30 | 80 percent |
| Active at day 90 | 65 percent |
| First attempt collection success | 70 percent |
| Claims paid within the promised SLA | 90 percent |
| At least one real claim paid and publicised in the market | Yes |
| Claims ratio | Within 40 to 75 percent, a wide band because the sample is small |

> **Kill criteria.** Day 90 retention below 40 percent. That means traders do not believe the promise, and no amount of engineering fixes disbelief.

## Phase 2: Prove it scales without us

Weeks 21 to 34 · three markets · target 6,000 traders

The phase where the association dashboard becomes the product. If a chairman cannot run enrolment and collection without us present, the model does not scale past one market.

| Priority | Ships |
| --- | --- |
| P0 | Association dashboard in full: bulk enrolment, roster, collection tracker, commission ledger, attestation tool (AD-01 to AD-06) |
| P0 | **Catastrophe event trigger** in the operations console: declare, geofence match, exclusion review, dual sign off, bulk approve, bulk disburse (OC-03) |
| P0 | Automated premium remittance and daily reconciliation with the insurer (OC-05) |
| P0 | Grace, lapse and reactivation automation (TA-13) |
| P0 | Exposure engine with a hard bind block at the per market cap (OC-01) |
| P0 | Regulatory returns export in NAICOM format (OC-08) |
| P1 | Referral programme, offline enrolment queue, USSD status check, multi language audio summaries, complaints register with the 14 day statutory clock |
| P2 | Fraud controls, tier upgrade flow, goodwill layer ledger |

**Exit gate.** 6,000 active traders · blended acquisition cost below ₦900 · day 90 retention at 65 percent sustained · at least one market wide catastrophe settlement executed end to end, live or in a full dress rehearsal with the insurer present · claims ratio inside 50 to 70 percent.

## Phase 3: Prove it compounds

Months 9 to 13 · target 30,000 traders

Association by association selling caps out around 40 markets. This phase tests whether cover can attach to a transaction the trader already makes.

| Initiative | Description |
| --- | --- |
| **SafeTI Inside, version 1** | Quote, bind, policy, claim and webhook API, the drop in web view SDK, and the sandbox (PA-01 to PA-07) |
| **Partner portal** | Keys, funnel dashboard, settlement statements, compliance pack (PP-01 to PP-04) |
| **First wallet integration** | One of OPay, Moniepoint or PalmPay. Offer surfaced at float top up or the daily settlement sweep. Premium debited from wallet balance |
| **Ajo digitisation integration** | Cover rides on the daily contribution. The closest structural analogue to the Ghana airtime attach |
| **Coinsurance panel expansion** | Add follower insurers to raise per market capacity from ₦400 million toward ₦1 billion |
| **Product extension** | Goods in transit cover for traders moving stock, and an income protection top up |
| **Trust infrastructure** | Publish a full annual claims report: every claim filed, paid and declined, with reasons and days to settle. Nobody in the Nigerian retail market does this |

**Exit gate.** 30 percent of new activations arriving through embedded channels · blended acquisition cost below ₦750 · 30,000 active traders · embedded cohort day 90 retention at least equal to the field cohort.

## Phase 4: Prove it travels

Months 14 to 18 · target 120,000 traders

| Initiative | Notes |
| --- | --- |
| **Geographic expansion** | Onitsha Main Market, Kano Kantin Kwari, Aba Ariaria. Each requires association relationships built from scratch. Budget three months of lead time per city |
| **SafeTI Takaful** | Shariah compliant variant underwritten by a licensed takaful operator, required for the northern expansion rather than optional. NIIRA 2025 provides for takaful by name |
| **Adjacent segments** | Okada and keke riders, artisans, roadside vendors. Same trust problem, same channel logic, different risk profile |
| **Partner API general availability** | Self serve onboarding for smaller platforms, with a standard agent appointment template pre agreed with the lead insurer |
| **Standalone insurtech evaluation** | Model the economics of the ₦1.5 billion general or ₦1 billion life route against staying a partnering insurtech. The answer is probably to stay. Decide with numbers rather than ambition |
| **Data product** | Aggregated anonymised market risk data has real value to insurers, reinsurers and state governments. Explore only with explicit consent and legal review under the Nigeria Data Protection Act |

## Summary timeline

| | W1 to W8 | W9 to W20 | W21 to W34 | M9 to M13 | M14 to M18 |
| --- | --- | --- | --- | --- | --- |
| **Phase** | 0 | 1 | 2 | 3 | 4 |
| **Product** | none | thin app plus manual ops | dashboard, catastrophe engine, exposure engine | SDK, API, partner portal | takaful, new cities, new segments |
| **Platform** | scope only | none | sandbox build | 2 partners live | self serve onboarding |
| **Regulatory** | licence plus NAICOM opinion | product approval | returns automation | partner agent appointments | takaful operator approval |
| **Traders** | 0 | 600 | 6,000 | 30,000 | 120,000 |
| **Gate** | term sheet | 65% D90 retention | CAC below ₦900 | 30% embedded activation | 2 new states plus takaful |

## What we are deliberately not building

| Not building | Why |
| --- | --- |
| An iOS application | Wrong device demographic for this segment. Android and PWA only |
| An in app wallet or stored balance | Regulatory burden, and no premium no cover means we must never hold float |
| An insurance marketplace or comparison engine | Choice paralysis for first time buyers, and aggregation sits awkwardly with our single panel structure |
| Motor insurance | Crowded, commoditised, price driven, and a compulsory line with different economics |
| Full health insurance | Requires a hospital provider network we cannot build. Hospital cash gives most of the benefit with none of the network |
| Credit or lending | Different licence, different risk, and it dilutes the trust proposition immediately |
| Automated claim decline of any kind | Explicitly prohibited by NAICOM, and it would destroy the only asset we have |
| Personalised or dynamic pricing | Prohibited without actuarial support and prior approval. Three static filed tiers instead |
| Our own underwriting licence in the first two years | ₦3 billion for microinsurance, ₦1.5 billion for standalone insurtech. Neither is a good use of the first ₦100 million |

## Dependencies that could move every date

1. **NAICOM's position on the association channel.** Could force a redesign of the entire field motion, or push us to embedded only distribution earlier than planned.
2. **Underwriter appetite for a geofenced correlated fire layer.** Could remove the headline benefit and reduce the product to hospital cash and death.
3. **Payment processor support for sub ₦500 recurring debits and NIBSS e mandates.** The economics of small ticket collection are not guaranteed and no processor has committed.
4. **Fire Service historical data access.** Without it, the price rests on an assumption rather than on evidence.
5. **A wallet platform's compliance appetite.** A platform can love the product commercially and still take two quarters to clear it internally.

Every date above assumes these resolve favourably. Saying so out loud in the pitch reads as rigour rather than weakness.
