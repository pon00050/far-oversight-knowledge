---
name: Detection Hook — Order Splitting
description: Complete anomaly-to-legal chain for order splitting fraud; FAR 13.003(c) prohibition; threshold-clustering signal; FCA liability per award; T4C and cross-fiscal-year false positives.
type: hook
domain: competition
tags: [order-splitting, far-13-003, sat, simplified-acquisition-threshold, cumulative-awards, false-claims-act, far-part-13, threshold-clustering]
far_parts: [13]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fca-doctrine]]"
  - "[[simplified-acquisition]]"
  - "[[threshold-history]]"
  - "[[extent-competed-codes]]"
  - "[[hook-sole-source-manipulation]]"
  - "[[fpds-field-map]]"
---

# Detection Hook — Order Splitting

---

## Violation Definition

**FAR 13.003(c):** "An agency shall not use a series of contracts to avoid the thresholds in
this subchapter."

A contracting officer who divides a unified requirement into multiple awards — each below the
Simplified Acquisition Threshold (SAT) — when the aggregate would exceed the SAT and require
full competition, violates this provision. Each individual order is nonetheless awarded through
an improper procedure because the threshold-avoidance intent taints the series.

The prohibition applies even when:
- Each individual order is from a separate program budget line
- The orders are placed in different calendar months
- The contracting officer claims the requirements were genuinely separate

The key question is always: were these orders for the same or similar supply/service, from the
same source, for the same underlying mission need?

---

## Observable Data Signal

**Primary pattern:** Same vendor UEI + same contracting office + N awards within a rolling
window, each below the applicable SAT, with aggregate value exceeding SAT.

**Data fields required:**
| Field | Source | Purpose |
|---|---|---|
| `awardee_uei` / `unique_award_key` | FPDS / USAspending | Identify vendor |
| `funding_office_code` or `contracting_office_code` | FPDS | Identify contracting office |
| `action_date` | FPDS / USAspending | Date of each award |
| `federal_action_obligation` | USAspending | Dollar value per award row |
| `award_id_piid` | USAspending | Contract identifier |
| `extent_competed` | FPDS | F or G code confirms SAP was used |

**Threshold to apply:** Use the SAT in effect at the contract `action_date`, not the current
SAT. See [[threshold-history]] — the SAT was $250,000 through September 30, 2025, and $350,000
from October 1, 2025.

---

## Detection Rule

```
Flag if:
  same vendor UEI (awardee_uei)
  + same contracting office (contracting_office_code)
  + N ≥ 3 awards in any 90-day rolling window
  + each award value < applicable SAT
  + sum of awards in window > applicable SAT
  + extent_competed ∈ {F, G, C}   (SAP or not competed)
```

**Strengthen the signal with:**
- Award descriptions/PSC codes are similar or identical across the series
- No competitive solicitation between awards (all F or G, no A or D)
- Combined value would have triggered HCA J&A approval tier (> $750K)
- Pattern recurs in multiple fiscal years with the same vendor/office pair

**Reduce false positive rate by excluding:**
- Awards to different products/services under a legitimate requirements contract (variable
  quantity contracts where each order is for a distinct discrete need)
- Emergency acquisitions (FAR Part 18) where urgency explains rapid sequential awards
- Awards spanning fiscal year boundaries for genuinely separate annual requirements

---

## FCA Liability Chain

1. Contracting officer splits a requirement known to aggregate above SAT
2. Each individual order is placed under SAP, bypassing competition FAR 13.003(c) prohibits
3. Each order generates an invoice (a claim for payment to the government)
4. Each invoice is a false claim because it was submitted under a contract obtained without
   the required competition procedure
5. **31 U.S.C. § 3729(a)(1)(A):** "Any person who knowingly presents, or causes to be
   presented, a false or fraudulent claim for payment or approval" is liable
6. If the vendor and CO conspired: both face liability; relator's share 15–30% of recovery

**Multiplier effect:** If a series of 8 split orders each worth $200K collectively reaches
$1.6M, the FCA treble damages exposure is $4.8M — significantly exceeding the contract value.

---

## Enforcement Pattern

GAO and agency Inspector General reports consistently identify order splitting as one of the
most common procurement violations. Enforcement characteristics:

- Most cases involve a complicit contracting officer directing work to a preferred vendor
- The split is often visible in FPDS but requires aggregation analysis to detect
- Cases that reach DOJ prosecution typically involve kickbacks accompanying the splitting
  (the order splitting is the mechanism; the kickback is the motive)
- Recoveries range from administrative corrective action (low-level cases) to criminal
  prosecution + FCA settlement (kickback-plus-splitting cases reaching into the millions)

The statistical anomaly alone is sufficient to prioritize for investigation; FCA filing
typically requires evidence of knowing intent, usually established through communications
or the implausibility of the "coincidental" splitting.

---

## Limitations

**What public data cannot show:**
- The contracting officer's intent — whether the splitting was knowing vs. inadvertent
- Whether the requirements were genuinely separate needs vs. artificially divided
- Internal communications establishing coordination between vendor and CO

**Whistleblower dependency:** Moderate — data analytics can identify the pattern with high
confidence; the intent element typically requires an insider (former employee, other CO, or
contracting file review) to establish.

**Fiscal year false positive:** Awards in September and October for the same recurring annual
requirement will appear in the same detection window but span fiscal years and budget cycles —
a legitimate pattern that produces a false positive. Apply fiscal-year filters to reduce.

---

## Clause Text Retrieval

> **FAR 13.003(c):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-13/section-13.003`
> Via ecfr-mcp: `lookup_far_clause(part=13, section="13.003")`

## Related

- [[simplified-acquisition]] — SAP framework and the documentation reduction that creates the fraud surface
- [[threshold-history]] — correct SAT by contract year
- [[hook-sole-source-manipulation]] — when the award is directly coded non-competitive rather than through splitting
