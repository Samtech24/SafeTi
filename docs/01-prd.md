# SafeTI: Product Requirements Document

**Micro insurance for Nigeria's informal trade economy**

| | |
|---|---|
| **Version** | 1.0 (MVP definition) |
| **Owner** | Product Manager |
| **Status** | For review |
| **Date** | August 2026 |
| **Companion docs** | [02 User Research](02-user-research.md) · [03 Roadmap](03-roadmap.md) · [04 Analytics Spec](04-analytics-spec.md) · [05 Screen Inventory](05-screen-inventory.md) · [Brief](06-brief.pdf) · [Pitch deck](07-pitch-deck.pptx) |

---

## 1. TL;DR

Nigerian market traders carry their entire net worth inside a wooden stall and have no cover against the fire, theft, illness or death that erases it. SafeTI is a micro insurance product built for how they actually earn: ₦25, ₦50 or ₦100 a day, cover up to ₦800,000, and payouts released by a verified event rather than by a loss assessor visiting a shop with no receipts.

SafeTI is not an insurer. SafeTI is a licensed partnering insurtech: the distribution, administration and claims experience layer sitting on a panel of NAICOM licensed Nigerian insurers who carry every naira of risk.

SafeTI runs **two motions on one platform**:

| Motion | What it is | Why it matters |
|---|---|---|
| **SafeTI Direct** | Cover sold through market trader associations, where the chairman is already trusted and already collecting dues | Solves trust and the cost of reaching a first time buyer |
| **SafeTI Inside** | An embedded insurance API and SDK so OPay, Moniepoint, PalmPay, *ajo* apps, distributor platforms and lenders can offer SafeTI cover inside a flow the trader is already in | Solves premium collection and drives blended acquisition cost below ₦750 |

**The bet:** traders do not refuse insurance because they do not want it. They refuse because nobody has ever collected from them in a rhythm that matches how they earn, or paid them in a way they could see.

---

## 2. Problem

### 2.1 The core problem

A trader's stock is uninsured, undocumented and concentrated in one building. One fire, one burglary, one hospital admission ends ten years of work. The recovery mechanism today is *ajo*, family loans, church or mosque collections, and starting again from zero. Nothing in that stack pays out fast, and nothing pays out enough.

### 2.2 Evidence

| Finding | Source and date |
|---|---|
| 42 major market fires across Nigeria between January 2023 and April 2025, destroying goods and property worth more than ₦30 billion. Lagos was the worst hit state | The Sun, 2025 |
| Lagos recorded more than 1,685 fire incidents in a single year, with estimated property losses of ₦19.7 billion | Lagos State, cited at the LAGBIS launch, July 2026 |
| The Mandilas building fire alone destroyed the goods of roughly 6,700 traders | NEMA, October 2025 |
| Nigeria has crossed 20 million insured lives, but only about 6 percent of them sit in the informal sector, which employs 93 percent of the workforce | TechCabal Insights, 2026 |
| Industry gross premium reached ₦2.3 trillion in Q4 2025, up 47.3 percent year on year, but the growth is concentrated in oil and gas (30.3 percent of non life) and fire (20.4 percent), which are corporate lines | Nairametrics on NAICOM data, April 2026 |
| Non life insurers settled 75.5 percent of claims; life insurers settled 65.5 percent | NAICOM Q4 2025 bulletin |
| Named blockers to retail uptake are weak trust, low financial literacy and poor product understanding, not price | CIIN and FSD Africa commentary, 2025 to 2026 |

Read those two premium lines together and the gap is obvious. The industry has capital and underwriting appetite. What it does not have is a way to reach a trader in Balogun for ₦50 a day.

### 2.3 Why existing insurance fails traders

| Barrier | What it looks like on the ground |
|---|---|
| **Wrong payment rhythm** | Insurers want an annual premium. Traders earn daily and budget in daily *ajo* contributions. |
| **Unassessable loss** | No receipts, no stock ledger, no valuation, no lease. A conventional fire claim cannot be assessed, so it is discounted or declined. |
| **Trust deficit** | Every market has a story about someone who paid and never got paid. A claim settlement rate of 75 percent looks fine in a bulletin and terrible in a market. |
| **Distribution economics** | An agent who spends 45 minutes selling a ₦350 weekly policy loses money. So no agent sells it. |
| **Product opacity** | Multi page policy wordings in legal English for customers who transact in Pidgin, Yoruba, Igbo and Hausa. |
| **Collection failure** | Even where a trader signs up, recurring collection on a volatile daily income is the single largest cause of lapse in micro insurance worldwide. |

### 2.4 Problem statement

> Nigerian market traders carry concentrated, correlated risk on assets they cannot document and want protection they cannot buy, because no product matches their payment rhythm, their trust threshold or their evidence.

---

## 3. Why now

Four things changed, and three of them changed in the last twelve months.

1. **The law changed.** The Nigeria Insurance Industry Reform Act 2025 was signed on 31 July 2025 and repealed the 2003 Insurance Act. It raises minimum capital, mandates claim settlement within 60 days of notification, creates a policyholder protection fund, and explicitly promotes digital distribution, electronic policies and data driven supervision.
2. **The regulator opened a door and then closed a different one.** NAICOM's Guidelines for Insurtech Operations took effect 1 August 2025 and created a **partnering insurtech** licence at ₦10 million capital plus ₦100 million professional indemnity, on a four year term. In April 2026 NAICOM raised the microinsurance underwriter capital requirement from a tiered ₦40 million to ₦600 million structure to a flat **₦3 billion**. Underwriting yourself is now firmly out of reach for a new entrant; partnering is the only viable route, and SafeTI is designed around that fact rather than treating it as a stopgap.
3. **Recapitalisation cleared the field.** NAICOM announced completion of the twelve month recapitalisation exercise on 2 August 2026, with 43 insurance and reinsurance companies meeting the new minimum capital requirement. Every one of those balance sheets now needs retail volume to earn a return on newly raised capital, and none of them has retail distribution into informal markets.
4. **The rails matured.** Nigeria's shared agent banking network has grown past two million outlets, and the OPay, Moniepoint and PalmPay terminal estates now reach every market in the country. Those apps sit on the phone of the trader we are selling to, hold their float, and can debit ₦50 without a card. That capability did not exist at scale five years ago and it is what makes **SafeTI Inside** possible.

A fifth signal is proof of concept in the same city. The Lagos State Building Insurance Scheme launched in July 2026 with nine NAICOM licensed insurers underwriting through a single digital platform against 500,000 target buildings. Multi insurer panels running on one piece of software are no longer theoretical in Nigeria.

---

## 4. Users

### 4.1 Primary persona: the trader

**Mama Chidi, 42, textiles, Balogun Market, Lagos Island**

- Turns over ₦40,000 to ₦150,000 on a good day; stock on hand worth ₦600,000 to ₦2,000,000
- Contributes ₦1,000 a day to an *ajo* collector; holds an OPay wallet and takes payment on a Moniepoint terminal
- Android phone, WhatsApp constantly open, low data plan, patchy signal inside the market building
- Has a NIN and a BVN. Has no receipts, no stock ledger and no lease
- Pays a monthly levy to the market association
- **Fear:** fire, and being sick for a week with no income coming in
- **Objection:** "Insurance people go collect money and disappear."

### 4.2 Secondary persona: the gatekeeper

**Alhaji Bello, 58, Chairman, Market Traders Association, 2,400 members**

- Controls access. No product reaches these traders without his blessing
- Already collects levies and already runs a welfare fund that pays small amounts at deaths and hospitalisations
- **Motivation:** visible value to members, a commission, and relief for the welfare fund
- **Objection:** "If this fails, my name is finished in this market."

### 4.3 Third persona: the platform partner

**Head of Financial Services, a payments or commerce platform with a large trader base**

- Owns the relationship, the wallet and the daily transaction. Has no insurance licence and no appetite to get one
- **Motivation:** a new revenue line, higher wallet stickiness, a reason for the trader to keep a balance
- **Requirement:** an API that does not put insurance liability or compliance burden on their balance sheet, and that does not degrade their own conversion

### 4.4 Fourth persona: the underwriter

**Portfolio Manager, a recapitalised mid tier Nigerian insurer**

- Has fresh capital and a mandate to grow retail
- **Fear:** correlated catastrophe. One market fire hitting hundreds of policies on the same night
- **Requirement:** capped aggregate exposure, clean digital data, actuarially defensible pricing, NAICOM approved product, and a partner that never touches premium

### 4.5 Explicitly out of scope for MVP

Farmers, motor owners, formal SMEs with audited books, market landlords, and non market informal workers such as riders and artisans. All viable later. None in the MVP.

---

## 5. Strategy

### 5.1 Two motions, one platform

SafeTI Direct proves the product works. SafeTI Inside makes it scale.

```
                    ┌─────────────────────────────┐
                    │      SAFETI PLATFORM        │
                    │  policy engine · pricing    │
                    │  claims engine · payouts    │
                    │  event ledger · compliance  │
                    └──────────────┬──────────────┘
             ┌─────────────────────┼─────────────────────┐
             │                     │                     │
      SAFETI DIRECT          SAFETI INSIDE         SAFETI PARTNERS
      trader app             API and SDK           ops console
      association            embedded in           insurer panel
      dashboard              OPay, Moniepoint,     regulator returns
                             PalmPay, ajo apps,
                             distributor apps
```

The platform is one codebase, one policy ledger and one claims engine. The surfaces differ; the risk logic does not. That matters because an insurer signing a coinsurance treaty needs to see one exposure register, not four.

### 5.2 Product principles

1. **The group is the customer; the trader is the user.** Every acquisition decision routes through an association, a platform or a collector round. Never a cold individual.
2. **A fixed payout beats a fair payout.** We pay a set amount on a verified trigger. We never argue about the value of undocumented stock.
3. **The name is the price.** SafeTI 25, SafeTI 50 and SafeTI 100 cost exactly that many naira per day. A trader who cannot read the tier table still knows what the tier costs.
4. **Every payout is public.** The claims wall is not a feature. It is the marketing, and it is the only asset that beats the market's collective memory of being cheated.
5. **Voice and vernacular over forms.** Pidgin by default, plus Yoruba, Igbo and Hausa. Voice notes wherever a text field would otherwise appear.
6. **One bar of signal.** Under 5 MB, offline enrolment queue, USSD fallback, SMS for every state change.
7. **We publish our claims ratio.** A micro insurance product paying out less than half of premium is extracting from poor customers. We target 58 to 62 percent and we say so out loud.
8. **We never hold premium.** Money moves trader to insurer. We are paid a fee. This is a legal requirement and a trust asset at the same time.

### 5.3 Goals and non goals

| # | Goal | Success looks like |
|---|---|---|
| G1 | Prove traders pay small, frequent premiums | 65 percent of activated traders still paid up at week 12 |
| G2 | Prove claims pay fast enough to build trust | 90 percent of valid claims paid within 72 hours, against the 60 day statutory ceiling |
| G3 | Prove group distribution works | Blended acquisition cost below ₦900 in year one |
| G4 | Prove the risk is underwritable | Claims ratio lands between 50 and 70 percent over the pilot |
| G5 | Prove the embedded channel compounds | At least 30 percent of new activations arriving through SafeTI Inside by month 12 |
| G6 | Prove the trust flywheel | 25 percent of new activations from member referral |

**Non goals for MVP:** becoming a licensed underwriter · health insurance requiring a provider network · motor, marine, agriculture or any compulsory line · an insurance comparison marketplace · nationwide launch · an iOS application · holding customer funds or operating a wallet · fully automated claim decisions of any kind.

---

## 6. The product

### 6.1 Concept in one line

> Pay like *ajo*. Get paid like a promise kept.

### 6.2 The three tiers

Tier names are the daily price, so the name teaches the cost. Premium is collected weekly by default, with daily and monthly options and prepayment allowed at any time.

| | **SafeTI 25** | **SafeTI 50** | **SafeTI 100** |
|---|---|---|---|
| **Daily equivalent** | ₦25 | ₦50 | ₦100 |
| **Weekly premium** | ₦175 | ₦350 | ₦700 |
| **Annual premium** | ₦9,100 | ₦18,200 | ₦36,400 |
| Market catastrophe, lump sum | ₦180,000 | ₦400,000 | ₦800,000 |
| Individual fire or burglary, lump sum | ₦70,000 | ₦160,000 | ₦320,000 |
| Hospital cash per night | ₦10,000 | ₦18,000 | ₦35,000 |
| Maximum nights per year | 5 | 6 | 7 |
| Death benefit to named next of kin | ₦130,000 | ₦300,000 | ₦600,000 |
| Funeral advance, paid within 48 hours | ₦20,000 | ₦40,000 | ₦75,000 |
| Waiting period | 30 days | 30 days | 30 days |
| **Modelled claims ratio** | **58.4%** | **59.4%** | **58.6%** |

**Design rationale.** Fire is the emotional hook but a rare event, so a fire only product feels like paying for nothing. Hospital cash is the frequent benefit: it gets used, it generates visible payouts, and it is what keeps the product alive between catastrophes. The funeral advance is new and deliberate. A death claim in Nigeria has an immediate cash requirement in the first 48 hours that no insurer meets, and meeting it is the single most memorable thing a micro insurer can do in a market community.

**Two variants beyond the base product:**

- **SafeTI Takaful.** A Shariah compliant version structured on the *takaful* model that NIIRA 2025 explicitly provides for, underwritten by a licensed takaful operator on the panel. Required, not optional, for the northern market expansion into Kano and Kaduna where a conventional contract will be refused by a significant share of traders. Same tiers, same triggers, different contract structure and different surplus treatment.
- **SafeTI Group.** An association or cooperative buys a block of cover for its members at a negotiated rate and administers it through the dashboard. This is the channel for markets where individual collection is culturally awkward.

### 6.3 How claims are triggered: the evidence ladder

This is the core of the product. Three tiers of evidence, matched to three tiers of verifiability.

| Tier | Event | Trigger and evidence | Trader effort | Target |
|---|---|---|---|---|
| **T1 · Index** | Declared market catastrophe (fire, flood, building collapse, demolition) | Official incident confirmation from the state Fire Service, LASEMA or NEMA. Every active policy geofenced to that market is matched automatically. No individual evidence at all | **Zero. No form is filed** | 72 hours, bulk processed |
| **T2 · Documented** | Hospital admission · death · declared civil disturbance | One document photographed: admission card, discharge summary, death certificate, or association attestation countersigned by two officers | One photo, one voice note | Funeral advance 48 hours; balance 5 working days |
| **T3 · Assessed** | Single stall fire or burglary outside a declared event | Association officer attestation plus geotagged photographs plus corroboration from two neighbouring stall holders on the roster | Photos, voice note, one officer visit | 5 working days |

**Why this converts an uninsurable risk into an underwritable one.** A market fire is a public, dated, third party verified event. If the trigger is "your market burned, and you were enrolled and geofenced there, and your premium was current," then nobody has to value anybody's goods. Adverse selection is bounded by the geofence, moral hazard is bounded by the fixed payout, and the loss adjustment expense that normally makes small claims uneconomic falls to almost nothing.

**Basis risk, stated plainly.** Index triggers can fail the customer. A trader whose stall was destroyed in a fire that the Fire Service never formally recorded would receive nothing under T1. This is the standard and correct criticism of parametric insurance and we mitigate it three ways:

1. Every T1 event that fails to trigger automatically falls back to T3 assessment rather than to a decline.
2. A **discretionary goodwill layer** of 2 percent of premium is held by the insurer panel and released by joint sign off for genuine losses outside the trigger definition. It is disclosed to traders in the policy summary.
3. The trigger definition is written into the policy in eight lines of Pidgin, and the enrolment flow requires the trader to hear it read aloud before payment.

### 6.4 Aggregate limits, stated to the customer

Every micro insurance scheme carrying correlated risk has an annual aggregate limit. Most hide it. SafeTI prints it: **cover for any single market event is capped at ₦400 million across all SafeTI policies in that market, and if claims in one event exceed the cap, every affected trader is paid the same proportion of their benefit and told exactly why.** Proportional reduction disclosed in advance is survivable. A silent decline is not.

---

## 7. Pricing and unit economics

> Figures below are produced by the model in [`model/pricing_model.py`](../model/pricing_model.py) and are directionally sound pending actuarial validation with the lead underwriter. This is not a rate filing.

### 7.1 Expected claims cost, anchor tier (SafeTI 50, ₦18,200 a year)

| Benefit | Payout | Assumed annual incidence | Expected cost |
|---|---|---|---|
| Market catastrophe | ₦400,000 | 0.88% | ₦3,520 |
| Individual fire or burglary | ₦160,000 | 0.70% | ₦1,120 |
| Hospital cash | ₦18,000 × 2.8 nights | 9.0% | ₦4,536 |
| Death plus funeral advance | ₦340,000 | 0.48% | ₦1,632 |
| **Total expected claims** | | | **₦10,808** |
| **Claims ratio** | | | **59.4%** |

**Where the 0.88 percent catastrophe figure comes from.** Roughly 18 significant market fires occur nationally per year, derived from the 42 recorded between January 2023 and April 2025. Assume a target market carries a 2.5 percent annual probability of a declarable event, and that around 35 percent of stalls are materially affected when one occurs. 0.025 × 0.35 = 0.0088. **This is our single most fragile input and we say so in every conversation.** Validating it against Lagos State Fire Service historical incident data is a blocking Phase 0 workstream.

### 7.2 Sensitivity, because a single point estimate is not a model

| Scenario | SafeTI 25 | SafeTI 50 | SafeTI 100 |
|---|---|---|---|
| Optimistic incidence | 31.3% | 31.9% | 31.5% |
| **Central** | **58.4%** | **59.4%** | **58.6%** |
| Pessimistic incidence | 109.3% | 111.2% | 109.9% |

The pessimistic column is the honest part. If every incidence assumption lands at the high end simultaneously, the book loses money. That is precisely why per market aggregate caps, a coinsurance panel and the insurer's own reinsurance treaty are structural requirements rather than nice to have. It is also why Phase 0 buys real incident data before a single policy is sold.

### 7.3 Premium decomposition, anchor tier

| Component | Share | Naira per year | Who receives it |
|---|---|---|---|
| Expected claims | 59.4% | ₦10,808 | Traders |
| Distribution commission | 12.5% | ₦2,275 | SafeTI, then split with the association or platform partner |
| Policy administration and claims handling | 4.0% | ₦728 | SafeTI |
| Insurer expense and capital charge | 11.0% | ₦2,002 | Insurer panel |
| Reinsurance and catastrophe load | 6.0% | ₦1,092 | Reinsurer |
| Insurer margin | 4.0% | ₦728 | Insurer panel |
| Buffer | 3.1% | ₦567 | Held against adverse development |

### 7.4 How SafeTI earns

| Line | Basis | Per trader per year |
|---|---|---|
| Distribution commission | 12.5% of premium, inside NAICOM intermediary caps | ₦2,275 |
| Policy administration and claims handling fee | Written into the SLA, subject to NAICOM approval | ₦728 |
| Platform and data fee | Flat annual fee billed to the insurer for the policy register, exposure engine and regulatory returns | ₦600 |
| **Total** | | **₦3,603** |

SafeTI Inside partners are paid out of the distribution commission line, typically 40 to 50 percent of it, which is why the embedded channel costs SafeTI less than the field channel even though the partner earns well.

### 7.5 Acquisition cost and payback

| Channel | Cost per activated trader | Why |
|---|---|---|
| Association direct | ₦1,400 | Field team, chairman commission, sponsored free week |
| Embedded partner | ₦420 | Revenue share only, no field cost, no demo day |
| Referral | ₦260 | One free week to each side |

| | Year 1 mix | Year 2 mix |
|---|---|---|
| Channel weighting | 70 / 20 / 10 | 35 / 50 / 15 |
| **Blended acquisition cost** | **₦1,090** | **₦739** |
| **Payback** | **3.6 months** | **2.5 months** |
| Lifetime value over 24 months | ₦5,765 | ₦5,765 |
| Ratio of lifetime value to acquisition cost | 5.3 | 7.8 |

The entire strategic argument for SafeTI Inside is in that table. The embedded channel does not just lower cost. It also collects premium from a wallet balance rather than from a card that declines, which is the real reason micro insurance books lapse.

### 7.6 Scale

| Active traders | Gross written premium | SafeTI revenue |
|---|---|---|
| 5,000 | ₦91m | ₦18m: a pilot |
| 25,000 | ₦455m | ₦90m: a company |
| 100,000 | ₦1.82bn | ₦360m: a business |
| 400,000 | ₦7.28bn | ₦1.44bn: a category leader |

For context, ₦1.82 billion of gross written premium at 100,000 traders would place the SafeTI book among the meaningful retail books in a market whose entire fire class wrote ₦321 billion in Q4 2025, almost all of it corporate.

### 7.7 Catastrophe exposure control

For a market with 2,000 active SafeTI 50 policies and a 35 percent hit rate, a single declared event costs roughly **₦280 million**. The absolute worst case, every policy hit, is ₦800 million.

Controls, in order of application:

1. **Per market aggregate cap of ₦400 million**, checked before any policy is bound, not after a fire.
2. **Coinsurance panel.** A lead insurer issues policies and handles claims as the single integration point. Followers take proportional shares on paper. SafeTI integrates once, the trader sees one brand, the panel absorbs one event.
3. **Insurer reinsurance treaty** sitting behind the panel.
4. **Geographic diversification rule.** No more than 35 percent of total active policies in any one local government area.
5. **Aggregate limit disclosed to the trader** as described in section 6.4.

---

## 8. MVP scope

### 8.1 Five surfaces

| Surface | User | Platform | Purpose |
|---|---|---|---|
| **A. Trader app** | Trader | Android and PWA, under 5 MB | Enrol, pay, claim, see payouts |
| **B. SafeTI Inside SDK** | Trader, inside a partner app | Drop in web view plus REST API | Quote, bind and claim without leaving the partner app |
| **C. Association dashboard** | Chairman, secretary, collector | Web | Bulk enrol, track collection, attest claims, earn commission |
| **D. Partner portal** | Platform partner | Web | Keys, sandbox, funnel analytics, settlement statements |
| **E. Ops console** | SafeTI operations and the insurer panel | Web | Underwrite, adjudicate, declare catastrophes, disburse, report |

### 8.2 Functional requirements

Priority key: **M** must have for MVP · **S** should have · **C** could have · **W** will not have this release

#### A. Trader app

| ID | Requirement | Pri |
|---|---|---|
| TA-01 | Language selection on first launch: Pidgin default, English, Yoruba, Igbo, Hausa | M |
| TA-02 | Signup with phone number and OTP. No email field anywhere in the product | M |
| TA-03 | Lite KYC: NIN entry verified against a NIMC accredited aggregator, selfie, stall photo | M |
| TA-04 | GPS capture at enrolment binding the policy to a market geofence, with the matched geofence shown back to the trader for confirmation | M |
| TA-05 | Plan picker showing all three tiers, payout in large type, premium as a daily equivalent, and a one tap audio explanation | M |
| TA-06 | Named next of kin with phone number, captured at enrolment and never at claim time | M |
| TA-07 | Payment setup with four rails: NIBSS direct debit mandate, wallet debit through a partner, POS agent code, bank transfer with reference | M |
| TA-08 | Home screen cover status card: ACTIVE, GRACE or LAPSED, with the next debit date and the exact payout amount | M |
| TA-09 | Plain language policy summary, maximum eight lines, with a mandatory audio playback before first payment, and a stored consent record | M |
| TA-10 | Claims wall: live feed of every payout showing initials, market, benefit type, amount and days to pay, including claims currently in review | M |
| TA-11 | Report a claim: pick event type, add photos, record a voice note, submit. No free text required | M |
| TA-12 | Claim tracker with four visible stages and a countdown against the SLA we promised, not the 60 day statutory ceiling | M |
| TA-13 | Grace period logic: 14 days after a missed payment before lapse, with reminders at days 1, 5 and 12 through SMS and in app | M |
| TA-14 | Prepay: buy 2, 4 or 12 weeks of cover in one payment during a good trading period | M |
| TA-15 | Referral: share a code, both parties receive one free week on the referred trader's first payment | S |
| TA-16 | Offline enrolment queue that syncs when connectivity returns | S |
| TA-17 | USSD fallback for status check, lapse warning and claim notification | S |
| TA-18 | Digital cover certificate sized for printing and display in the stall | S |
| TA-19 | Complaint submission with a case reference and a 14 day resolution clock | M |
| TA-20 | In app wallet or stored balance | W |

#### B. SafeTI Inside (embedded)

| ID | Requirement | Pri |
|---|---|---|
| PA-01 | REST API: quote, bind, policy retrieval, cancel, claim submission, claim status | M |
| PA-02 | Drop in web view SDK rendering the full enrol and claim flow inside the partner app, themed to partner brand within accessibility constraints | M |
| PA-03 | Webhooks for every policy and claim state change, signed, with retry and replay | M |
| PA-04 | Idempotency keys on every write endpoint | M |
| PA-05 | Sandbox environment with seeded traders, simulated catastrophe events and test payouts | M |
| PA-06 | Wallet debit integration: partner debits the trader's balance and remits premium directly to the insurer collection account | M |
| PA-07 | Single sign on handoff so a trader already authenticated in the partner app never re enters a phone number or OTP | M |
| PA-08 | Partner scoped identity: a trader who holds cover bought through two partners resolves to one policy holder via NIN | M |
| PA-09 | Trigger offer at contextual moments: float top up, daily settlement, loan disbursement, stock purchase | S |
| PA-10 | White label claims wall widget the partner can render in their own app | S |
| PA-11 | Data portability export so a partner can leave with their customers' policy records | S |

#### C. Association dashboard

| ID | Requirement | Pri |
|---|---|---|
| AD-01 | Association account with role permissions for chairman, secretary and collector | M |
| AD-02 | Bulk enrolment through CSV upload or assisted sequential flow | M |
| AD-03 | Member roster with live cover status per member | M |
| AD-04 | Collection tracker: paid, in grace, lapsed, with one tap reminder | M |
| AD-05 | Commission ledger with payout history and the next payment date | M |
| AD-06 | Attestation tool: an officer submits a signed statement supporting a member's claim, with a countersignature requirement for T2 and T3 | M |
| AD-07 | Broadcast messaging to members over SMS and WhatsApp | S |
| AD-08 | Market level impact view: enrolment percentage, claims paid, total value delivered into the market | S |

#### D. Partner portal

| ID | Requirement | Pri |
|---|---|---|
| PP-01 | API key management with separate sandbox and live credentials | M |
| PP-02 | Funnel dashboard: offer shown, offer accepted, policy bound, first premium collected, retained at day 90 | M |
| PP-03 | Settlement statements showing commission earned per period, reconcilable to the penny | M |
| PP-04 | Compliance pack: the partner's agent appointment under the lead insurer, SLA, and product disclosure documents | M |
| PP-05 | Cohort retention view by partner acquisition week | S |

#### E. Ops console

| ID | Requirement | Pri |
|---|---|---|
| OC-01 | Policy register with per market, per partner and per insurer exposure totals, and a hard block on binding past the market cap | M |
| OC-02 | Claims queue with SLA timers, evidence viewer, and approve or decline with a mandatory written reason | M |
| OC-03 | **Catastrophe event trigger**: declare an event at a named market, attach the official incident reference, auto match every active geofenced policy, review exclusions, bulk approve, bulk disburse | M |
| OC-04 | Human review gate on every decline. No fully automated rejection anywhere in the system, enforced at the data layer, not by policy | M |
| OC-05 | Premium remittance: instant pass through to the insurer collection account, with a daily reconciliation file. SafeTI holds no float at any point | M |
| OC-06 | Claims ratio monitoring by tier, market, partner and enrolment cohort | M |
| OC-07 | Coinsurance share allocation across the panel, computed at event level so each insurer sees its own liability immediately | M |
| OC-08 | Regulatory returns export: policy register, claims register, complaints register, in NAICOM's required format | M |
| OC-09 | Fraud controls: duplicate NIN, image hash matching, claim clustering alerts, velocity checks on new enrolment before a declared event | S |
| OC-10 | Goodwill layer ledger: track the 2 percent discretionary pool, its balance and every release | S |

### 8.3 Critical user flows

**Flow 1: Enrolment, target under 4 minutes**
Association meeting or partner app prompt → language select → phone and OTP, skipped entirely in the embedded flow → NIN, selfie, stall photo → market matched by GPS and confirmed by the trader → tier picked → next of kin named → policy summary heard in the chosen language → payment rail set up → cover pending → active when the first premium clears.

**Flow 2: Collection, weekly**
Debit attempted on the trader's chosen day, defaulting to the day after their busiest trading day → success sends an SMS and holds status ACTIVE → failure retries at 24 and 72 hours, then sends a POS agent code → still unpaid at day 14, cover lapses, and both the trader and the association are notified → reactivation available for 60 days without a new waiting period if the missed weeks are paid.

**Flow 3: Individual claim, target 72 hours to 5 days**
Trader taps Report → picks the event → adds photos and a voice note → association officer is notified automatically and attests → ops reviews with the evidence viewer → approved → insurer disburses to the trader's account → SMS confirmation → entry posts to the claims wall.

**Flow 4: Market catastrophe, target 72 hours and zero trader effort**
Fire reported → ops verifies against the Fire Service, LASEMA or NEMA and records the official reference → declares the event in the console → the system pulls every active policy geofenced to that market → exclusions surfaced for review, being policies in waiting period, lapsed or flagged → ops lead and insurer delegate both sign off → bulk approve → bulk disburse → every affected trader receives an SMS and a payout without filing anything.

**Flow 4 is the product. It is also the pitch.**

---

## 9. SafeTI Inside: the platform layer

### 9.1 Why this exists

Association selling caps out. A field team can reach perhaps 40 markets. There are far more markets in Lagos State than any field team can reach, and millions of traders sitting inside apps that already know who they are, already hold their money, and already debit them daily.

Every successful micro insurance programme in the world went through a rail that already existed: Tigo and MTN through airtime in Ghana, PasarPolis through ride hailing and commerce platforms in Indonesia, PMJJBY through mass bank accounts in India. SafeTI Inside is that rail for Nigeria, and the rail is the agent banking network.

### 9.2 Integration model

| Layer | Who | Responsibility |
|---|---|---|
| Risk | Insurer panel | Underwrites, holds capital, carries all liability |
| Product and platform | SafeTI | Pricing engine, policy ledger, claims engine, compliance, returns |
| Distribution and customer | Partner | Owns the relationship, presents the offer, debits the wallet |
| Physical touch | Association officers and agents, appointed by the insurer | Attestation, enrolment support, claim corroboration |

### 9.3 API surface, MVP

```
POST   /v1/quotes                  price a trader against tiers
POST   /v1/policies                bind cover, returns policy_id and status
GET    /v1/policies/{id}           status, benefits, next debit, geofence
POST   /v1/policies/{id}/cancel    cancel with pro rata refund rules
POST   /v1/premiums                record a premium collection and remit
POST   /v1/claims                  file a claim with evidence references
GET    /v1/claims/{id}             claim status and SLA countdown
GET    /v1/events                  declared catastrophe events by market
POST   /v1/evidence                signed upload URL for photo or audio
GET    /v1/markets                 geofence catalogue with capacity remaining
```

Webhook topics: `policy_activated`, `policy_lapsed`, `policy_reactivated`, `premium_collected`, `premium_failed`, `claim_filed`, `claim_approved`, `claim_declined`, `claim_paid`, `catastrophe_declared`, `catastrophe_settled`.

Every event carries `trader_ref`, `partner_ref`, `market_id`, `tier`, `occurred_at` in ISO 8601 with a West Africa Time offset, and an `idempotency_key`. The webhook schema is deliberately identical to the analytics event schema in doc 04, so a partner's product team and our product team look at the same nouns.

### 9.4 Priority integration targets

| Target | Why | Trigger moment |
|---|---|---|
| OPay, Moniepoint, PalmPay | Wallet balance and agent network already inside every market | Float top up, daily settlement sweep |
| *Ajo* and thrift digitisation apps | Identical payment rhythm, identical trust structure | Daily contribution |
| Distributor and B2B commerce platforms | Stock value is known, which improves tier recommendation | Stock purchase |
| Micro lenders | Cover protects their loan book as much as the trader | Loan disbursement |
| Market association management software | Membership roster already digitised | Levy collection |

### 9.5 What we will not do in the platform layer

We will not build a comparison marketplace, we will not let a partner set their own price, and we will not allow a partner to present the product without the audio policy summary. Pricing and disclosure are regulated functions and a partner cannot inherit them.

---

## 10. Regulatory architecture

This section is the difference between a project and a company. Nigeria's insurance law changed materially in the last twelve months and most competing pitches will still be quoting the 2003 Act.

### 10.1 Licence position

| Item | Requirement | SafeTI position |
|---|---|---|
| Licence | Partnering insurtech under NAICOM's Guidelines for Insurtech Operations, effective 1 August 2025 | ₦10m minimum capital held throughout, ₦100m professional indemnity, four year term, renewal applied for 45 days before expiry |
| Why not standalone insurtech | ₦1.5bn general or ₦1bn life per category, plus 50 percent of minimum capital deposited with the Central Bank | Out of reach and unnecessary. We do not want the risk |
| Why not a microinsurance underwriter | Raised to a flat ₦3bn in April 2026, replacing the ₦40m, ₦100m and ₦600m tiers | Definitively closed as a founding route |
| Corporate | CAC incorporation with insurtech as the sole business object, five year business plan, pre registration interview | Phase 0 workstream |
| Key people | Insurance Operations Officer with an insurance degree or professional certification and five years experience, plus a Technology Operations Officer, both approved by NAICOM before appointment | Two named hires gate the licence application |
| Product | Every product and pricing model requires prior NAICOM approval. Dynamic pricing without actuarial support is prohibited | Our three tiers are static and filed. No personalised pricing in MVP |
| Marketing | Advertisements require prior NAICOM approval | Creative approval built into the launch schedule |

### 10.2 The physical marketing question, answered

NAICOM's insurtech guidelines prohibit a partnering insurtech from "marketing or selling of insurance products using physical interactions or engagements as done by conventional insurance operators." Any association led model that ignores this is building on sand.

**SafeTI's structural answer: SafeTI never conducts physical marketing.**

- SafeTI's own activity is entirely digital: the app, the SDK, the API, the ops console and the analytics.
- Every physical touchpoint, meaning association officers, POS agents and *ajo* collectors, is appointed as an **agent of the lead insurer** under the insurer's own agency arrangements, contracted to the insurer, trained by the insurer, and paid commission by the insurer.
- SafeTI supplies those agents with software and is paid a platform fee for it.
- The SLA between SafeTI and the lead insurer states this allocation explicitly, and the allocation is disclosed to NAICOM in the licence application rather than discovered during a supervision visit.

This is not a workaround. It is the same separation of roles that made Tigo Family Care work in Ghana, where the telco owned the customer, the platform owned the technology, and the insurer carried the risk. We are asking for written confirmation from NAICOM before launch regardless, and it remains a Phase 0 blocking item.

### 10.3 Claims and consumer protection

| Requirement | Source | SafeTI implementation |
|---|---|---|
| Claims settled within 60 days of notification | NIIRA 2025 | We promise 72 hours and 5 days. The statutory ceiling is our floor, not our target |
| No fully automated claim rejection | Insurtech Guidelines | Enforced at the data layer. A decline record cannot be written without a human reviewer identifier and a written reason |
| Liability for product and claims rests with the insurer, not the technology platform | Insurtech Guidelines and SLA | Stated in the policy summary and in the partner contract |
| No holding of client premium | Insurtech Guidelines and "no premium no cover" | Premium moves trader to insurer collection account through a licensed payment service provider. SafeTI is invoiced separately for fees |
| Complaints resolved at senior management level within 14 days | NAICOM | Complaint register in the ops console with a hard SLA timer and a monthly report |
| No dark patterns | Insurtech Guidelines | Cancellation is two taps from the home screen and never buried |
| Data protection | Nigeria Data Protection Act 2023, Cybercrimes Act | NIN linked identity, two factor authentication, encrypted evidence store, ten year retention, annual independent audit, documented backup and disaster recovery |
| Cross border digital sales | Insurtech Guidelines | Not applicable. Nigeria only in MVP |

### 10.4 Where NIIRA 2025 actively helps

- It **mandates digital distribution and electronic policies**, which removes the wet signature argument that has historically blocked micro insurance enrolment.
- It **provides for microinsurance and takaful as named product classes**, which is the legal basis for SafeTI Takaful.
- It **creates a policyholder protection fund**, which is a genuine answer to the trader objection that the insurer might collapse.
- It **raises capital and completes recapitalisation**, which means the 43 compliant insurers now have both the balance sheet and the commercial pressure to want a retail book they cannot build themselves.

---

## 11. Metrics

Full definitions, event taxonomy, funnel specifications and cohort methodology live in `04 Analytics and Instrumentation Spec`. The headline only:

**North Star: Protected Trader Weeks.** The cumulative count of weeks of active, fully paid cover delivered to distinct traders.

It is a flow metric, it only counts weeks that were actually paid for, and it cannot be moved by any single function alone. Growing it requires acquisition, successful collection and retained belief simultaneously. Sign up counts would flatter us. This will not.

**Counter metric: Claim Promise Index**, the percentage of claims settled inside the SLA SafeTI promised the trader at submission. If Protected Trader Weeks grows while the Claim Promise Index falls, we are selling a promise we cannot keep and we stop selling.

---

## 12. Risks and mitigations

| # | Risk | Severity | Mitigation |
|---|---|---|---|
| R1 | No insurer will underwrite correlated market fire on undocumented stock | Critical | Approach the recapitalised mid tier panel with a capped, geofenced, coinsured layer. Fallback launch with hospital cash, death and funeral advance only, build twelve months of loss data, add fire when it is priceable |
| R2 | A catastrophe exceeds the book's capacity | Critical | Per market aggregate cap enforced at bind time, coinsurance panel, insurer reinsurance treaty, geographic concentration rule, and a proportional reduction clause disclosed to traders in advance |
| R3 | The physical marketing restriction invalidates the association channel | High | The insurer agent structure in section 10.2, plus written NAICOM confirmation as a Phase 0 blocker |
| R4 | Collection fails against volatile daily income | High | Weekly not monthly, four payment rails, wallet debit through SafeTI Inside, retry logic tuned to market days, 14 day grace, prepay during good weeks |
| R5 | The 0.88 percent catastrophe incidence assumption is wrong | High | Buy Lagos Fire Service historical incident data in Phase 0. Price conservatively until twelve months of own loss data exists. Reprice at renewal, never mid term |
| R6 | An association chairman captures or misuses funds | High | Premium never touches the association. It flows trader to insurer. The chairman earns commission only, paid by the insurer on verified collections |
| R7 | Fraud through staged losses or duplicate claims | Medium | Fixed payouts remove the inflation incentive, geofencing, NIN deduplication, 30 day waiting period, image hash matching, enrolment velocity checks before declared events, officer attestation creating social accountability |
| R8 | Basis risk leaves a genuinely affected trader unpaid | High | Automatic fallback from index to assessed, the 2 percent goodwill layer, and disclosure of the trigger in plain Pidgin at enrolment |
| R9 | A platform partner treats us as a commodity and switches | Medium | Defensibility sits in the claims data, the geofence catalogue, the insurer panel relationships and the regulatory approvals. Not in the SDK. Multi year exclusives with the first three partners in each category |
| R10 | Acquisition cost exceeds ₦900 blended | High | Kill any channel that breaches the ceiling within one cohort. The embedded channel exists specifically to pull the blend down |
| R11 | We are perceived as an insurer and inherit liability | Medium | "We are not an insurer" appears in the policy summary, the app footer, the partner contract and the pitch |

---

## 13. Dependencies

| Dependency | Owner | Blocking |
|---|---|---|
| Lead underwriter signed to term sheet | Founder and business development | **Yes.** Nothing ships without this |
| NAICOM partnering insurtech licence | Insurance Operations Officer | **Yes** |
| NAICOM product and rate approval | Insurance Operations Officer | **Yes** |
| Written NAICOM position on the association channel | Insurance Operations Officer | **Yes** |
| Payment service provider supporting sub ₦500 recurring debits and NIBSS e mandates | Engineering | **Yes** |
| NIN verification through a NIMC accredited aggregator | Engineering | **Yes** |
| First three association memoranda of understanding | Business development | **Yes** |
| Bulk disbursement rail | Engineering | Yes, before the first claim |
| First embedded partner signed to a pilot | Partnerships | No, Phase 3 |
| Lagos State Fire Service historical incident data | Operations | No, but the price is an assumption without it |
| Nigeria Insurance Industry Database connectivity | Engineering | No, needed before regulatory returns |

---

## 14. Open questions

1. Will NAICOM confirm in writing that association officers appointed as the lead insurer's agents fall outside the physical marketing prohibition on partnering insurtechs? **Blocking. Resolve first.**
2. Will a lead insurer accept a geofenced index trigger as sufficient proof of loss, or insist on individual assessment for every claim?
3. What is the true annual incidence of declarable fire events per Lagos market? Everything in section 7 rests on this.
4. Is weekly the right cadence, or does daily collection through a wallet outperform it? Test both in Phase 1.
5. Who funds the sponsored free period: SafeTI, the association, the insurer, or the platform partner as an acquisition cost?
6. Can association commission be paid without the association itself requiring a NAICOM agent licence, or does each officer need individual appointment?
7. Does the 2 percent goodwill layer create a regulatory problem by looking like an unapproved benefit, and should it instead be filed as a formal discretionary benefit within the product?

---

## 15. Glossary

| Term | Plain meaning |
|---|---|
| **Premium** | What the trader pays |
| **Payout or benefit** | What the trader receives when something happens |
| **Claims ratio** | Claims paid divided by premiums collected. Too low is exploitative. Too high is unsustainable |
| **Underwriter** | The licensed insurer carrying the risk. Not SafeTI |
| **Coinsurance** | Several insurers each taking a proportional share of the same policy |
| **Reinsurance** | Insurance an insurer buys to protect itself |
| **Correlated risk** | One event causing many claims at once, such as a market fire |
| **Index or parametric trigger** | Payment released by a verified event rather than by assessing individual loss |
| **Basis risk** | The gap between what an index trigger pays and what the customer actually lost |
| **Partnering insurtech** | NAICOM licence category for a technology firm distributing and administering insurance for a licensed insurer |
| **Takaful** | Shariah compliant mutual insurance, provided for by name in NIIRA 2025 |
| **NIIRA 2025** | Nigeria Insurance Industry Reform Act 2025, signed 31 July 2025 |
| **Acquisition cost** | Cost to acquire one paying trader |
| **Lapse** | Cover ending because premium stopped |
| **Gross written premium** | Total premium sold |
