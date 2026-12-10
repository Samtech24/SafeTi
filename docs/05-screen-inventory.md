# SafeTI: Screen Inventory and Design Files

Two Figma files, four pages of screens, one definition per screen. This page ties them together and to the analytics taxonomy in [04-analytics-spec.md](04-analytics-spec.md).

## The two files

| File | What it is for | Pages |
| --- | --- | --- |
| **SafeTI Wireframes** | The design record. Every screen at three fidelities, so a reviewer can look at structure, then content, then finish | 01 Wireframes · 02 Low fidelity · 03 High fidelity |
| **SafeTI Prototype** | The thing you press play on in a demo. Finished design only, split by surface so each page is its own clickable app | 01 Android app · 02 Web app · 03 API and integrations |

The same 42 screens appear in both. High fidelity frames in the wireframes file carry the **canonical name with no prefix**, identical to the prototype file, so the two line up screen for screen.

## The fidelity ladder

| Fidelity | Frame prefix | What it shows | What you review on it |
| --- | --- | --- | --- |
| **Wireframe** | `wire · ` | Greyscale, no shadows, squared corners, panels outlined, body copy drawn as grey lines. Headings, labels, numbers and table headers stay real | Is every screen present, is the structure right, does every route exist |
| **Low fidelity** | `lofi · ` | Real copy, flat, colour desaturated 78 percent so the lane hues are still faintly legible | Is the wording right, is the hierarchy right, is anything missing from a screen |
| **High fidelity** | none | The finished design | Is it ready to build |

A screen is written **once**. The three pages are three renderings of that one definition, so they cannot drift apart.

## Naming

The frame name **is** the `screen_name` property in the Event Catalogue. A designer renames a frame and the analytics contract changes with it, deliberately and visibly.

`screen_name` is always `<surface>_<side>_<screen>`:

- surface: `app`, `web` or `api`
- side: `client`, `org` or `insurer`
- screen: what it is

So `web_insurer_claim_panel` is the insurer's claim panel in the web app, and nobody has to look it up.

## The nine journeys

Three surfaces multiplied by three sides.

| Tag | Journey | Who | Starts at |
| --- | --- | --- | --- |
| A1 | The trader, Android | Aisha, foodstuff, Balogun | `app_client_language` |
| A2 | The association officer | Appointed agent of the lead insurer | `app_org_login` |
| A3 | The field assessor | Insurer assessor, works offline | `app_insurer_queue` |
| B1 | Trader self service | Same policy on a laptop | `web_client_login` |
| B2 | Association admin console | Chairman and secretary | `web_org_dashboard` |
| B3 | Underwriting and claims console | Insurer portfolio manager | `web_insurer_portfolio` |
| C1 | Partner integration | OPay, Moniepoint, PalmPay, lenders | `api_client_overview` |
| C2 | Bulk enrolment and reporting | Association back office | `api_org_bulk` |
| C3 | Webhooks, delivery and bordereau | The risk carrier | `api_insurer_webhooks` |

### Two cross surface moments worth demonstrating

1. Sign and release a claim in the **insurer** console and you land on the **trader's** screen showing Paid. Disburse a catastrophe to 487 traders and the next thing you see is what the trader sees.
2. Press **Simulate a market fire** in the API sandbox and you land in the insurer's webhook delivery log. The integration story and the claims story are the same story.

## A · The app, Android, 360 x 780

| Side | screen_name | What it is |
| --- | --- | --- |
| Client | `app_client_language` | Choose the language you think in |
| Client | `app_client_otp` | Phone number and the SMS code, with the USSD path |
| Client | `app_client_kyc` | Who are you and what do you sell |
| Client | `app_client_geofence` | Which market is your shop in |
| Client | `app_client_plan` | Pick what you can pay every day |
| Client | `app_client_summary` | What you are buying, with the Pidgin audio |
| Client | `app_client_payment` | How you want to pay |
| Client | `app_client_home` | Cover status, next debit, market limit used |
| Client | `app_client_wall` | Who got paid, including the declines |
| Client | `app_client_claim_report` | What happened, four taps and a photo |
| Client | `app_client_claim_tracker` | Claim state machine and the promise clock |
| Client | `app_client_home_paid` | Home after the payout, with the SMS |
| Organization | `app_org_login` | Officer sign in as an appointed agent of the insurer |
| Organization | `app_org_roster` | 487 members, 31 needing attention |
| Organization | `app_org_enrol` | Enrol a line at a time, with the drop off |
| Organization | `app_org_collections` | Money in, by rail, with the grace window |
| Insurer | `app_insurer_queue` | Cases today, offline mode on |
| Insurer | `app_insurer_case` | Before and after photos, checks, fraud score |
| Insurer | `app_insurer_verdict` | The finding, and the rule that software cannot decline |

## B · The web app, 1440 x 900

| Side | screen_name | What it is |
| --- | --- | --- |
| Client | `web_client_login` | Sign in with your phone, no password |
| Client | `web_client_dashboard` | You are covered, plus the market limit in use |
| Client | `web_client_policy` | What is covered and what is not, printed plainly |
| Client | `web_client_claim_new` | Report a loss |
| Client | `web_client_claim_status` | Claim status with the full signing trail |
| Organization | `web_org_dashboard` | Enrolment funnel and the commission owed |
| Organization | `web_org_roster` | Member register |
| Organization | `web_org_bulk_enrol` | Bulk enrolment with per trader consent |
| Organization | `web_org_collections` | Collections by rail, and the no premium no cover rule |
| Insurer | `web_insurer_portfolio` | The book by market |
| Insurer | `web_insurer_exposure` | Catastrophe exposure against the caps |
| Insurer | `web_insurer_claim_panel` | Evidence, checks and dual sign off |
| Insurer | `web_insurer_catastrophe` | 487 policies matched with nobody filing |
| Insurer | `web_insurer_disbursed` | Disbursed in 71 hours, by rail |

## C · The API, 1440 x 900

| Side | screen_name | What it is |
| --- | --- | --- |
| Client | `api_client_overview` | Architecture and the eight endpoints |
| Client | `api_client_quickstart` | Two curl calls: price, then bind |
| Client | `api_client_sandbox` | Console, test data and the fire simulator |
| Client | `api_client_sdk` | Three lines of Kotlin and the offer card inside a partner app |
| Organization | `api_org_bulk` | Bulk enrolment job and its consent states |
| Organization | `api_org_reports` | Collections and commission, pulled not typed |
| Insurer | `api_insurer_webhooks` | Eleven topics, signed, replayable |
| Insurer | `api_insurer_delivery_log` | Delivery log with replay |
| Insurer | `api_insurer_bordereau` | Bordereau, panel split and open exceptions |

## How the screens are built

Both Figma files are generated by a plugin rather than drawn by hand. The wireframe, the low fidelity sheet, the high fidelity sheet and the prototype all come from one source, so none of them can quietly fall behind the others.

Prototype reactions sit on **invisible tap targets** named `tap · <purpose>` at 0.001 opacity, placed over each control. The visual design stays editable without breaking the prototype, and every connection is readable by name in the layers panel. Anything that ends up without a destination is deleted at the end of the build, so every `tap ·` layer you can see is a real connection.

Counts as built: **126 screens and 276 connections** in the wireframes file, **42 screens and 92 connections** in the prototype file.
