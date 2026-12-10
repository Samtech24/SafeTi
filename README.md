# SafeTI: Micro Insurance for Nigerian Market Traders

> Pay like ajo. Get paid like a promise kept.

SafeTI is a product concept for micro insurance built around how Nigerian market traders actually earn, save and trust. Traders pay ₦25, ₦50 or ₦100 a day and get cover up to ₦800,000. When a market burns, payouts are triggered by the official fire report, so no trader fills a form or argues about the value of stock they never had receipts for.

This repo holds the full product work I did on SafeTI (formerly MarketPadi), originally built as a competition entry: the PRD, user research plan, roadmap, analytics spec, screen inventory, product brief, pitch deck, a working prototype and the pricing model behind every number.

**Role:** Product Manager (solo) · **Date:** August 2026 · **Status:** Concept, pre pilot

**▶ [Open the working prototype](https://samtech24.github.io/safeti/prototype/)** · [Read the 6 page brief](docs/06-brief.pdf) · [Pitch deck](docs/07-pitch-deck.pptx)

![Ops console after a market fire: 487 traders matched and paid](assets/prototype-ops-console.png)

---

## Start here: the two minute demo

1. Open the [prototype](https://samtech24.github.io/safeti/prototype/) and enrol Aisha in the trader app. Listen to the policy summary (the pay button stays locked until it finishes), pick a payment rail.
2. On her home screen, tap **Demo: skip 30 days** so her waiting period is over.
3. Open the **Ops console**, go to **Catastrophe**, declare a fire at Balogun Market, sign as both the SafeTI ops lead and the insurer delegate, and disburse.
4. Tap **See what Aisha sees**. She was paid ₦400,000 without filing anything.

Watch the analytics stream on the right the whole time: every click fires the event from the analytics spec, and partner webhooks print in amber. Also try filing and approving a hospital claim, buying cover inside the fictional PayWallet app, and the fire simulator in the API sandbox.

| Trader after the payout | On a phone |
| --- | --- |
| ![Trader paid](assets/prototype-trader-paid.png) | ![Mobile](assets/prototype-mobile.png) |

## The problem

A trader's stock is uninsured, undocumented and concentrated in one building. One fire ends ten years of work.

- 42 major market fires hit Nigeria between January 2023 and April 2025, with more than ₦30 billion in losses
- Only about 6 percent of Nigeria's 20 million insured lives are in the informal sector, which employs 93 percent of workers
- Insurers have the capital. What they lack is a way to reach a trader in Balogun for ₦50 a day

Traders don't hate insurance. They don't trust it, and nothing about how it is sold or paid matches how they live.

## The product in one table

| | SafeTI 25 | SafeTI 50 | SafeTI 100 |
| --- | --- | --- | --- |
| Weekly premium | ₦175 | ₦350 | ₦700 |
| Market fire payout | ₦180,000 | ₦400,000 | ₦800,000 |
| Hospital cash per night | ₦10,000 | ₦18,000 | ₦35,000 |
| Funeral advance in 48 hours | ₦20,000 | ₦40,000 | ₦75,000 |
| Modelled claims ratio | 58.4% | 59.4% | 58.6% |

The tier name is the daily price, so a trader who can't read the table still knows what it costs.

## Key product decisions

1. **Partner, don't underwrite.** NAICOM raised microinsurance underwriter capital to ₦3 billion in April 2026. SafeTI is designed as a partnering insurtech that never holds premium or risk.
2. **Fixed payouts on a verified trigger.** A market fire is public and dated. Paying a fixed amount on the official report removes the loss assessor and the argument.
3. **Basis risk is handled up front.** If a real loss misses the trigger, it falls back to an assessed claim, with a 2 percent goodwill pool, not a decline.
4. **The claims wall is the marketing.** Every payout is public, including declines, because one visible payout beats any advert in a market that remembers being cheated.
5. **Two channels, one platform.** SafeTI Direct sells through trader associations to prove it works. SafeTI Inside embeds in OPay, Moniepoint and PalmPay to make it scale.
6. **No physical marketing by SafeTI.** Every field touchpoint is appointed as an agent of the lead insurer, which keeps the model inside NAICOM's insurtech rules.

## Metrics

- **North Star:** Protected Trader Weeks, the weeks of active, fully paid cover delivered to distinct traders
- **Counter metric:** Claim Promise Index, the share of claims paid within the time we promised on screen
- **Stop rule:** if Protected Trader Weeks grows but the Claim Promise Index drops below 85 percent, new enrolment pauses

## What's in this repo

| Path | What it is |
| --- | --- |
| [docs/01-prd.md](docs/01-prd.md) | Product requirements: problem, personas, tiers, claims triggers, pricing, MVP scope, API, regulation, risks |
| [docs/02-user-research.md](docs/02-user-research.md) | Desk research findings, international case studies, interview guides for four user groups, concept test card |
| [docs/03-roadmap.md](docs/03-roadmap.md) | 18 month roadmap in five phases, each with an exit gate and kill criteria |
| [docs/04-analytics-spec.md](docs/04-analytics-spec.md) | North Star, event naming rules, three funnels, cohort model, guardrails |
| [docs/05-screen-inventory.md](docs/05-screen-inventory.md) | All 42 screens across three surfaces and three user sides, tied to analytics names |
| [docs/06-brief.pdf](docs/06-brief.pdf) | Six page product brief, the ten minute version |
| [docs/07-pitch-deck.pptx](docs/07-pitch-deck.pptx) | Pitch deck with speaker notes |
| [model/pricing_model.py](model/pricing_model.py) | Pricing and unit economics model that produces the numbers in the PRD |
| [prototype/index.html](prototype/index.html) | Working prototype: trader app, SafeTI Inside in a partner wallet, association dashboard, ops console and API sandbox on one shared state, with a live analytics stream. One file, no install |
| [assets/](assets/) | Screenshots |

The Figma files (126 screens at three fidelities, and the 42 screen clickable prototype) and the Notion and Miro workspaces are described in the [screen inventory](docs/05-screen-inventory.md) and the brief.

## Run the pricing model

Needs Python 3.8 or newer. No extra packages.

```bash
python model/pricing_model.py
```

It prints the claims ratio per tier, a sensitivity table, revenue per trader, acquisition cost, payback and scale. Change any assumption at the top of the file and run it again.

## What I'd validate first

The roadmap starts with eight weeks of no product building, because the biggest risks are not technical:

1. Will a licensed insurer underwrite correlated market fire on a geofenced trigger?
2. Will NAICOM confirm in writing that the association channel is allowed?
3. Is the 0.88 percent catastrophe incidence assumption close to real Lagos Fire Service data?

## Disclaimer

SafeTI is a concept project. Figures come from public sources up to August 2026 and from my own model, and have not been validated by an actuary or regulator. Market and company names are used for context only.
