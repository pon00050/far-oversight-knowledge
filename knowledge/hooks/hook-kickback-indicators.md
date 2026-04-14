---
name: Detection Hook — Kickback and Integrity Violation Indicators
description: Complete anomaly-to-legal chain for kickback detection using proxy signals; Anti-Kickback Act (41 U.S.C. ch. 87); Procurement Integrity Act post-employment bar; sole-source + CO pattern + pricing anomaly as joint signal; all signals are proxy only.
type: hook
domain: integrity
tags: [kickback, anti-kickback-act, procurement-integrity-act, revolving-door, post-employment, co-relationship, sole-source-concentration, pricing-anomaly, 18-usc-207, 41-usc-87, proxy-signals]
far_parts: [3]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fca-doctrine]]"
  - "[[anti-kickback-act]]"
  - "[[procurement-integrity-act]]"
  - "[[hook-sole-source-manipulation]]"
  - "[[extent-competed-codes]]"
  - "[[fpds-field-map]]"
---

# Detection Hook — Kickback and Integrity Violation Indicators

---

## Violation Definition

**Anti-Kickback Act (41 U.S.C. ch. 87 / FAR 3.502):** Prohibits giving, soliciting, or
accepting anything of value to improperly obtain or reward favorable treatment in a federal
prime contract or subcontract. Also prohibits including kickback costs in prices charged to
the government.

**Procurement Integrity Act (41 U.S.C. § 2102 / FAR 3.104):** Prohibits disclosure of source
selection information (bid prices, competitive range determinations, evaluation rankings) before
award. Prohibits procurement officials from accepting compensation from a contractor they awarded
a contract >$10M to within one year of leaving that role.

A kickback is almost never visible in public procurement data. What is visible are the
behavioral patterns that typically accompany kickback relationships: concentrated sole-source
awards to a specific vendor from a specific contracting officer, pricing above market, and
timing correlations between government employment and private-sector moves.

These are **proxy signals only** — they are appropriate for investigation prioritization, not
for FCA filing without non-public corroborating evidence.

---

## Observable Data Signal

**Signal 1 — CO-vendor relationship concentration:**
| Check | Source | Threshold |
|---|---|---|
| Sole-source awards (C/G codes) to same vendor from same CO/office | FPDS `extent_competed` + `contracting_office_code` + `awardee_uei` | ≥ 3 awards in 36 months |
| Total sole-source value to that vendor from that office | FPDS `federal_action_obligation` | > $1,000,000 |
| Absence of competitive awards to any other vendor for same PSC | FPDS `product_or_service_code` | Same PSC codes, no competing awardees |

**Signal 2 — Pricing above benchmark:**
| Check | Source | Threshold |
|---|---|---|
| Award value per unit or per labor hour | FPDS `federal_action_obligation` / contract scope | > 20% above median for same NAICS/PSC/agency cluster |
| Sole-source pricing premium | Comparison of C-coded vs. A-coded awards for same NAICS/PSC | Significant premium on non-competed awards |

**Signal 3 — CO departure timing (revolving door):**
| Check | Source | Threshold |
|---|---|---|
| Contracting officer's name in FPDS award records | FPDS (name field, where available) | Identifies the individual CO |
| CO departure + vendor hire | Public records (LinkedIn, corporate announcements, FOIA) | Departure within 12 months of last sole-source award > $10M |
| PIA 1-year bar trigger | Contract value > $10,000,000 | Activates 41 U.S.C. § 2104 bar |

---

## Detection Rule

**Primary rule (CO-vendor concentration):**
```
Flag if:
  same contracting_office_code
  AND same awardee_uei
  AND count(awards) ≥ 3
  AND sum(federal_action_obligation) > $1,000,000
  AND ≥ 2 of those awards are extent_competed ∈ {C, G}
  OVER any 36-month rolling window
```

**Pricing anomaly rule:**
```
For each NAICS + PSC + agency cluster:
  median_price  = median(federal_action_obligation / normalized_units) across all A-coded awards
  vendor_price  = federal_action_obligation / normalized_units for C-coded awards to same vendor

Flag if vendor_price > 1.20 × median_price
  AND extent_competed ∈ {C, G}
```

**Revolving door rule** (requires non-public data for confirmation, but public data establishes timing):
```
Flag if:
  federal_action_obligation > $10,000,000
  AND extent_competed ∈ {C, G}
  AND contracting_officer_name (FPDS, where populated) is identifiable
  AND the same individual appears in vendor employment records within 12 months
```

---

## FCA Liability Chain

**Kickback path (41 U.S.C. ch. 87 + FCA):**
1. CO accepts a kickback (money, gifts, future employment promise) from vendor
2. CO awards sole-source contracts to vendor based on the improper inducement
3. Vendor submits invoices; CO approves them
4. Each invoice is a false claim — the entire contract was obtained through fraud
5. **31 U.S.C. § 3729(a)(1)(A):** each payment = false claim; treble damages + civil penalties
6. **Anti-Kickback Act civil:** 2× the kickback amount, independent of FCA
7. **Criminal exposure:** 18 U.S.C. fine + up to 10 years imprisonment

**Procurement Integrity Act path:**
1. CO shares source selection information with preferred vendor before award
2. Vendor uses non-public pricing data to structure a winning but inflated bid
3. Contract awarded; invoices submitted
4. FCA exposure if DOJ establishes that the corrupted award information was material to payment
5. PIA criminal: fine + up to 5 years imprisonment per 41 U.S.C. § 2105

**Revolving door path (18 U.S.C. § 207(c) / 41 U.S.C. § 2104):**
- PIA bar violation (>$10M contract): administrative sanctions + criminal fine
- Not a per se FCA violation without establishing the quid-pro-quo corrupted the award

---

## Joint Signal Probability

These signals are most meaningful in combination:

| Signals Present | Investigative Priority |
|---|---|
| CO concentration alone | Low — many legitimate programs have preferred vendors |
| CO concentration + pricing premium | Medium — warrants contract file review |
| CO concentration + pricing premium + post-employment correlation | High — warrants formal investigation |
| Any combination + whistleblower report | Highest — proceed to formal referral |

No single proxy signal is sufficient for FCA filing. The combination substantially raises the
probability that a kickback or integrity violation underlies the pattern.

---

## Enforcement Pattern

Kickback prosecutions in federal procurement typically:
- Begin with a whistleblower or a competing vendor complaint
- Involve a cooperating witness (often the CO, who pleads and cooperates against the vendor)
- Result in DOJ joint criminal + civil resolution — criminal guilty plea by the CO + FCA
  settlement with the vendor
- Recovery: vendor pays 3× value of tainted contracts; CO faces imprisonment

The statistical patterns described above can surface candidates; enforcement requires the
investigative step of obtaining internal communications, financial records, or cooperating testimony.

---

## Limitations

**All signals are proxy signals only.** Actual kickback evidence — financial transfers, meeting
records, agreements — is not available in public procurement data. FPDS/USAspending/SAM.gov can
establish the opportunity and pattern; they cannot prove the kickback.

**FPDS CO name field:** The contracting officer name field in FPDS is not consistently populated
across agencies and years. Revolving door detection from FPDS alone is limited. FOIA requests
for contracting files can supplement.

**Pricing benchmark limitation:** Price comparisons require normalized units (hours, items, tasks)
that may not be extractable from FPDS contract descriptions alone. NAICS/PSC-level benchmarks
are approximate.

---

## Clause Text Retrieval

> **FAR 3.502 (Kickbacks):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-3/subpart-3.5/section-3.502`
> **FAR 3.104 (Procurement Integrity):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-3/subpart-3.1/section-3.104`
> **41 U.S.C. ch. 87:**
> `https://www.law.cornell.edu/uscode/text/41/subtitle-I/division-B/chapter-87`

## Related

- [[anti-kickback-act]] — statute details and civil/criminal penalties
- [[procurement-integrity-act]] — post-employment bar and source selection information
- [[hook-sole-source-manipulation]] — the operational vehicle kickbacks typically use
