"""
SafeTI pricing and unit economics model.

Reproduces the numbers in docs/01-prd.md, sections 7.1 to 7.6:
expected claims cost per tier, claims ratio, sensitivity, SafeTI revenue
per trader, blended acquisition cost, payback and scale.

Run:  python model/pricing_model.py
Only the Python standard library is used.

These figures are directional and pending actuarial validation with a
lead underwriter. This is not a rate filing.
"""

from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Incidence assumptions (annual probability per policy)
# ---------------------------------------------------------------------------
MARKET_EVENT_PROBABILITY = 0.025   # chance a target market has a declarable event in a year
SHARE_OF_STALLS_AFFECTED = 0.35    # share of stalls materially hit when one occurs
# 0.025 x 0.35 = 0.00875, rounded to 0.88 percent as in the PRD
CATASTROPHE_INCIDENCE = 0.0088

INDIVIDUAL_LOSS_INCIDENCE = 0.0070  # single stall fire or burglary
HOSPITAL_INCIDENCE = 0.090          # at least one admission in the year
AVERAGE_HOSPITAL_NIGHTS = 2.8       # paid nights per admission
DEATH_INCIDENCE = 0.0048

# Sensitivity: all incidence assumptions moved together. Multipliers match
# the optimistic and pessimistic columns of the PRD sensitivity table.
SCENARIOS = {"Optimistic": 0.537, "Central": 1.0, "Pessimistic": 1.872}


@dataclass
class Tier:
    name: str
    daily_premium: int
    catastrophe_payout: int
    individual_payout: int
    hospital_per_night: int
    max_nights: int
    death_benefit: int
    funeral_advance: int

    @property
    def weekly_premium(self) -> int:
        return self.daily_premium * 7

    @property
    def annual_premium(self) -> int:
        return self.weekly_premium * 52

    def expected_claims(self, multiplier: float = 1.0) -> dict:
        nights = min(AVERAGE_HOSPITAL_NIGHTS, self.max_nights)
        lines = {
            "Market catastrophe": self.catastrophe_payout * CATASTROPHE_INCIDENCE,
            "Individual fire or burglary": self.individual_payout * INDIVIDUAL_LOSS_INCIDENCE,
            "Hospital cash": self.hospital_per_night * nights * HOSPITAL_INCIDENCE,
            "Death plus funeral advance": (self.death_benefit + self.funeral_advance) * DEATH_INCIDENCE,
        }
        return {k: v * multiplier for k, v in lines.items()}

    def claims_ratio(self, multiplier: float = 1.0) -> float:
        return sum(self.expected_claims(multiplier).values()) / self.annual_premium


TIERS = [
    Tier("SafeTI 25", 25, 180_000, 70_000, 10_000, 5, 130_000, 20_000),
    Tier("SafeTI 50", 50, 400_000, 160_000, 18_000, 6, 300_000, 40_000),
    Tier("SafeTI 100", 100, 800_000, 320_000, 35_000, 7, 600_000, 75_000),
]
ANCHOR = TIERS[1]

# ---------------------------------------------------------------------------
# SafeTI revenue per trader (anchor tier)
# ---------------------------------------------------------------------------
DISTRIBUTION_COMMISSION = 0.125
ADMIN_AND_CLAIMS_FEE = 0.04
PLATFORM_FEE_PER_TRADER = 600

# ---------------------------------------------------------------------------
# Acquisition
# ---------------------------------------------------------------------------
CAC = {"Association direct": 1_400, "Embedded partner": 420, "Referral": 260}
CHANNEL_MIX = {
    "Year 1": {"Association direct": 0.70, "Embedded partner": 0.20, "Referral": 0.10},
    "Year 2": {"Association direct": 0.35, "Embedded partner": 0.50, "Referral": 0.15},
}
LTV_MONTHS = 24
SHARE_OF_MONTHS_PAID = 0.80  # average share of the 24 months a trader stays paid up


def naira(x: float) -> str:
    return f"N{x:,.0f}"


def revenue_per_trader(tier: Tier = ANCHOR) -> dict:
    p = tier.annual_premium
    return {
        "Distribution commission": p * DISTRIBUTION_COMMISSION,
        "Admin and claims handling fee": p * ADMIN_AND_CLAIMS_FEE,
        "Platform and data fee": PLATFORM_FEE_PER_TRADER,
    }


def blended_cac(mix: dict) -> float:
    return sum(CAC[channel] * share for channel, share in mix.items())


def main() -> None:
    print("=" * 64)
    print("SafeTI pricing model")
    print("=" * 64)
    print(f"Catastrophe incidence: {MARKET_EVENT_PROBABILITY} x {SHARE_OF_STALLS_AFFECTED}"
          f" = about {CATASTROPHE_INCIDENCE:.2%}  (the most fragile input)\n")

    print("Tiers")
    for t in TIERS:
        print(f"  {t.name:<11} {naira(t.weekly_premium):>6}/week  {naira(t.annual_premium):>8}/year"
              f"  claims ratio {t.claims_ratio():.1%}")

    print(f"\nExpected claims cost, {ANCHOR.name}")
    for line, cost in ANCHOR.expected_claims().items():
        print(f"  {line:<30} {naira(cost):>9}")
    total = sum(ANCHOR.expected_claims().values())
    print(f"  {'Total':<30} {naira(total):>9}  ({total / ANCHOR.annual_premium:.1%})")

    print("\nSensitivity (claims ratio)")
    print("  " + " " * 12 + "".join(f"{t.name:>12}" for t in TIERS))
    for scenario, m in SCENARIOS.items():
        print(f"  {scenario:<12}" + "".join(f"{t.claims_ratio(m):>12.1%}" for t in TIERS))

    rev = revenue_per_trader()
    rev_total = sum(rev.values())
    print(f"\nSafeTI revenue per trader per year ({ANCHOR.name})")
    for line, value in rev.items():
        print(f"  {line:<30} {naira(value):>9}")
    print(f"  {'Total':<30} {naira(rev_total):>9}")

    monthly = rev_total / 12
    ltv = monthly * LTV_MONTHS * SHARE_OF_MONTHS_PAID
    print(f"\nLifetime value over {LTV_MONTHS} months: {naira(ltv)}")
    print("Acquisition and payback")
    for year, mix in CHANNEL_MIX.items():
        cac = blended_cac(mix)
        print(f"  {year}: blended CAC {naira(cac)}, payback {cac / monthly:.1f} months,"
              f" LTV/CAC {ltv / cac:.1f}")

    print("\nScale")
    for traders in (5_000, 25_000, 100_000, 400_000):
        gwp = traders * ANCHOR.annual_premium
        print(f"  {traders:>7,} traders  GWP {naira(gwp):>15}  SafeTI revenue {naira(traders * rev_total):>15}")

    print("\nCatastrophe exposure, one market with 2,000 SafeTI 50 policies")
    hit = 2_000 * SHARE_OF_STALLS_AFFECTED * ANCHOR.catastrophe_payout
    print(f"  Expected event cost {naira(hit)}, worst case {naira(2_000 * ANCHOR.catastrophe_payout)},"
          f" per market cap N400,000,000")


if __name__ == "__main__":
    main()
